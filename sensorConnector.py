import serial
import threading
import time
from serial.tools import list_ports

class SensorConnector():
    def __init__(self):
        self.sensor = None
        self.found_port = None
        self.is_connected = False

        self.data = None

    def find_serial(self):
        if self.found_port:
            return True
        for port in list_ports.comports():
            try:
                # Only check if port can be opened, don't assign to self.sensor yet
                test_sensor = serial.Serial(port.device, baudrate=115200, timeout=1.0)
                if test_sensor is not None:
                    test_sensor.close()
                    self.found_port = port.device
                    return True
            except:
                continue
        self.found_port = None
        return False

    def connect(self):
        if not self.found_port:
            return False
        try:
            self.sensor = serial.Serial(self.found_port, baudrate=115200, timeout=1.0)
            if self.sensor.is_open:
                time.sleep(1)
                if self.sensor.in_waiting > 0:
                    self.is_connected = True
                    self.thread = threading.Thread(target=self.sensor_thread)
                    self.thread.daemon = True
                    self.thread.start()
                else:
                    print("No data from sensor")
                return True
        except Exception as e:
            print(f"Error connecting to sensor: {e}")
            pass
        return False

    def disconnect(self):
        pass

    def get_data(self):
        return self.data

    def start(self):
        if self.find_serial():
            print("Serial found")
            if self.connect():
                print("Connected to sensor")
            else:
                print("Failed to connect")
        else:
            print("No serial found")

    def sensor_thread(self):
        while self.is_connected:
            if self.sensor and self.sensor.is_open:
                try:
                    if self.sensor.in_waiting > 0:
                        self.data = self.sensor.read(self.sensor.in_waiting)
                    else:
                        time.sleep(0.01)
                except:
                    self.is_connected = False
                    print("Sensor connection lost")
            else:
                time.sleep(0.1)

