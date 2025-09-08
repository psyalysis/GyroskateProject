class DataProcessor():
    def __init__(self):
        self.history = []
        self.history_size = 2
        self.last_data = None

    def process(self, data):
        if self.last_data == data:
            return self.last_data
        self.last_data = data


        angles = data['angles']
        gyro = data['gyro']
        
        angles = {
            'x': round(angles['x'], 2),
            'y': round(angles['y'], 2),
            'z': round(angles['z'], 2)
        }
        gyro = {
            'x': round(gyro['x'], 2),
            'y': round(gyro['y'], 2),
            'z': round(gyro['z'], 2)
        }

        data = {
            'gyro': gyro,
            'angles': angles
        }

        self.history.append(data)
        if len(self.history) > self.history_size:
            self.history.pop(0)

        def average(lst, key, axis):
            return round(sum(d[key][axis] for d in lst) / len(lst), 2)

        smoothed_gyro = {axis: average(self.history, 'gyro', axis) for axis in ['x', 'y', 'z']}
        smoothed_angles = {axis: average(self.history, 'angles', axis) for axis in ['x', 'y', 'z']}
        processed_data = {
            'gyro': smoothed_gyro,
            'angles': smoothed_angles
        }
        
        return processed_data