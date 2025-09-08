import config

class TrickHandler():
    def __init__(self):
        self.total_rotation = {"x": 0, "y": 0, "z": 0}
        self.is_tricking = False
        self.previous_angles = None

    def get_angle_change(self, prev_angle, current_angle):
        """Calculate angle change handling wrapping, allowing multiple rotations"""
        diff = current_angle - prev_angle
        # Normalize to [-180, 180] range to handle wrapping
        while diff > 180:
            diff -= 360
        while diff < -180:
            diff += 360
        return diff

    def start_trick(self):
        self.total_rotation = {"x": 0, "y": 0, "z": 0}
        self.is_tricking = True

    def update_trick(self, angles):
        if self.is_tricking:
            if self.previous_angles is None:
                self.previous_angles = angles
            for axis in angles:
                angle_change = self.get_angle_change(self.previous_angles[axis], angles[axis])
                self.total_rotation[axis] += angle_change
            self.previous_angles = angles

    def end_trick(self):
        self.is_tricking = False
        print(f"Total rotation: {self.total_rotation}")
        total_flips = abs(round(self.total_rotation["z"] / 360))  # z-axis for flipsi
        total_shuvs = abs(round(self.total_rotation["y"] / 180))  # y-axis for shuvs
        print(f"Total flips: {total_flips}")
        print(f"Total shuvs: {total_shuvs}")
        
        # Fix: Use correct axes for cleanliness
        flip_cleanliness = abs(self.total_rotation["z"] % 360) if total_flips > 0 else 0
        shuv_cleanliness = abs(self.total_rotation["y"] % 180) if total_shuvs > 0 else 0

        self.trick_stat = {
            "landed": None,
            "perfect": None,
            "flipped": total_flips > 0,
            "shuvved": total_shuvs > 0,
            "trick_name": None
        }

        # Determine trick name ONCE with correct axes
        self.trick_stat["trick_name"] = self.determine_trick_name(
            round(self.total_rotation["z"] / 360),  # z for flips
            round(self.total_rotation["y"] / 180)   # y for shuvs
        )
        
        # Landing logic (rest of your existing code)
        if total_flips > 0 and total_shuvs > 0:
            if flip_cleanliness > config.FLIP_LANDED_THRESHOLD and shuv_cleanliness > config.SHUV_LANDED_THRESHOLD:
                self.trick_stat["landed"] = False
                self.trick_stat["perfect"] = False
                print(f"Not landed")
            else:
                if flip_cleanliness < config.FLIP_LANDED_THRESHOLD / 2 and shuv_cleanliness < config.SHUV_LANDED_THRESHOLD / 2:
                    self.trick_stat["perfect"] = True
                    print(f"Perfect")
                else:
                    self.trick_stat["perfect"] = False
                self.trick_stat["landed"] = True
                print(f"Landed")

        if total_flips == 0 and total_shuvs == 0:
            self.trick_stat["trick_name"] = "None"
            self.trick_stat["landed"] = False
            self.trick_stat["perfect"] = False
            print(f"None")
        else:
            if total_flips > 0 and total_shuvs == 0:
                if flip_cleanliness > config.FLIP_LANDED_THRESHOLD:
                    self.trick_stat["landed"] = False
                    self.trick_stat["perfect"] = False
                    self.trick_stat["trick_name"] = "None"
                else:
                    if flip_cleanliness < config.FLIP_LANDED_THRESHOLD / 3:
                        self.trick_stat["perfect"] = True
                    else:
                        self.trick_stat["perfect"] = False
                    self.trick_stat["landed"] = True
                    print(f"Landed")
            if total_shuvs > 0 and total_flips == 0:
                if shuv_cleanliness > config.SHUV_LANDED_THRESHOLD:
                    self.trick_stat["landed"] = False
                    self.trick_stat["perfect"] = False
                    print(f"Not landed")
                else:
                    if shuv_cleanliness < config.SHUV_LANDED_THRESHOLD / 3:
                        self.trick_stat["perfect"] = True
                    else:
                        self.trick_stat["perfect"] = False
                    self.trick_stat["landed"] = True
            # REMOVE the duplicate trick_name assignment at line 91
        print(f"Trick ended with total rotation: {self.total_rotation}")
        print(f"Trick stats: {self.trick_stat}")

        return self.trick_stat
        
    def determine_trick_name(self, flips, shuvs):
        # Add return for edge case
        if flips == 0 and shuvs == 0:
            return "None"
            
        # Kickflip
        if flips != 0 and shuvs == 0:
            if flips > 0:
                return "Kickflip"
            if flips < 0:
                return "Heelflip"
        elif shuvs != 0 and flips == 0:
            if shuvs > 0:
                return "Shuvit"
            if shuvs < 0:
                return "FsShuvit"
        elif flips != 0 and shuvs != 0:
            if flips > 0 and shuvs > 0:
                return "Kickflip Shuvit"
            if flips < 0 and shuvs > 0:
                return "Heelflip Shuvit"
            if flips > 0 and shuvs < 0:
                return "Kickflip FsShuvit"
            if flips < 0 and shuvs < 0:
                return "Heelflip FsShuvit"
        
        # Fallback return
        return "Unknown"

