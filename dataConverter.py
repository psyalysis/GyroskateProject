import math
import time


class DataConverter():
    def __init__(self):
        self.calibration_data = None
        self.calibration_offset = None
        self.calibrated_data = None
        self.gyro = None
        self.gyro_history = []  # Rolling window for gyro magnitude
        self.rolling_window_size = 18  # Rolling average of 20 frames
        self.stability_threshold = 20
        self.last_calibration_time = 0

    def _parse_16bit_signed(self, high_byte, low_byte, scale_factor=1.0):
        """Parse 16-bit signed integer from two bytes."""
        value = (high_byte << 8 | low_byte) & 0xFFFF
        if value > 32767:
            value -= 65536
        return value / 32768.0 * scale_factor

    def convert(self, data):
        converted_data = data
        if not data.startswith(b'Ua') or len(data) < 20:
            return

        try:
            sensor_bytes = data[2:20]
            # Parse gyro data (previous 6 bytes before angle data)
            self.gyro = {
                'x': self._parse_16bit_signed(sensor_bytes[7], sensor_bytes[6], 2000.0),
                'y': self._parse_16bit_signed(sensor_bytes[9], sensor_bytes[8], 2000.0),
                'z': self._parse_16bit_signed(sensor_bytes[11], sensor_bytes[10], 2000.0)
            }
            raw_angles = {
                'x': self._parse_16bit_signed(sensor_bytes[13], sensor_bytes[12], 180.0),
                'y': self._parse_16bit_signed(sensor_bytes[15], sensor_bytes[14], 180.0),
                'z': self._parse_16bit_signed(sensor_bytes[17], sensor_bytes[16], 180.0)
            }
            
            converted_data = {
                'gyro': self.gyro,
                'angles': raw_angles
            }
            self.calibrated_data = self.calibrate(converted_data)
        except:
            pass

        return self.calibrated_data

    def calibrate(self, data):
        if self.calibration_data is None:
            self.calibration_data = data
        else:
            self.calibration_offset = {
                    'x': self.calibration_data['angles']['x'],
                    'y': self.calibration_data['angles']['y'],
                    'z': self.calibration_data['angles']['z']
                }
        data['angles'] = {
            'x': data['angles']['x'] - self.calibration_offset['x'],
            'y': data['angles']['y'] - self.calibration_offset['y'],
            'z': data['angles']['z'] - self.calibration_offset['z']
        }
        return data
