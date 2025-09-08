import math
import config
import time

class DataAnalyzer():
    def __init__(self):
        self.trick_start_time = None
        self.player_state = None
        self.still_frames = 0
        self.required_still_frames = 2
        self.previous_gyro = None
        self.previous_angles = None
        
    def analyze(self, data):
        gyro_magnitude = math.sqrt(data['gyro']['x']**2 + data['gyro']['y']**2 + data['gyro']['z']**2)
        current_angles = data['angles']
        
        is_tricking = self.player_state == "tricking"

        # Check if we're still (low gyro and stable angles)
        is_still = self._is_still(gyro_magnitude, current_angles)
        
        # Trick detection
        trick_condition = (gyro_magnitude > config.TRICK_THRESHOLD and not is_tricking)

        # Land detection - need 2 consecutive frames of stillness while tricking
        land_condition = (
            is_tricking and 
            is_still and 
            self.still_frames >= self.required_still_frames and
            time.time() - self.trick_start_time > config.MIN_AIR_TIME
        )
        
        # Update still frame counter
        if is_still and is_tricking:
            self.still_frames += 1
        else:
            self.still_frames = 0

        if trick_condition:
            self.trick_start_time = time.time()
            print(f"Trick started")
            self.player_state = "tricking"
            self.still_frames = 0
        elif land_condition:
            self.player_state = "landed"
            print(f"Landed")
            self.still_frames = 0
        elif is_tricking and time.time() - self.trick_start_time > config.MAX_AIR_TIME:
            # Force land after max air time
            self.player_state = "landed"
            print(f"Forced land - max air time")
            self.still_frames = 0
            
        # Store current data for next frame comparison
        self.previous_gyro = data['gyro'].copy()
        self.previous_angles = current_angles.copy()
        
        return self.player_state
    
    def _is_still(self, gyro_magnitude, current_angles):
        """Check if the skateboard is still (low gyro and stable angles)"""
        if self.previous_gyro is None or self.previous_angles is None:
            return False
            
        # Check if gyro is below threshold
        gyro_still = gyro_magnitude < config.LAND_THRESHOLD
        
        # Check if angles haven't changed significantly
        angle_change = 0
        for axis in ['x', 'y', 'z']:
            angle_diff = abs(current_angles[axis] - self.previous_angles[axis])
            # Normalize angle difference to 0-180 range
            angle_diff = min(angle_diff, 360 - angle_diff)
            angle_change += angle_diff
            
        angles_stable = angle_change < 15  # degrees total change across all axes
        
        return gyro_still and angles_stable