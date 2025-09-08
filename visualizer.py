import pygame
import config

class Visualizer():
    def __init__(self):
        self.sprite_map = None
        self.sprite_metadata = {}
        self.last_sprite = None
        self.skateboard_angle = {'x': 0, 'y': 0, 'z': 0}
        self.sprite_map = pygame.image.load("sprites/skateboard_sprite_map.png")
        try:
            
            with open("sprites/sprite_map_metadata.txt", 'r') as f:

                for line in f:
                    if " -> " in line:
                        try:
                            rotation_part, position_part = line.strip().split(" -> ")
                            x, y, z = map(int, rotation_part.split("_"))
                            row, col = map(int, position_part.split(","))
                            key = f"{int(x)}_{int(y)}_{int(z)}"
                            self.sprite_metadata[key] = {'row': row, 'col': col}
                        except:
                            continue
        except:
            self.sprite_map = None
            pass

    def visualize(self, processed_data, analyzed_data, screen):
        
        # Render the skateboard sprite
        if self.sprite_map is not None:
            sprite = self.determine_sprite(processed_data['angles'], analyzed_data)
                
            sprite_width = sprite.get_width() * 4
            sprite_height = sprite.get_height() * 4
            scaled_sprite = pygame.transform.scale(sprite, (sprite_width, sprite_height))
            
            # Center the sprite on screen
            center_x = (config.SCREEN_WIDTH - sprite_width) // 2
            center_y = (config.SCREEN_HEIGHT - sprite_height) // 2
            
            screen.blit(scaled_sprite, (center_x, center_y))
        else:
            print(f"No sprite map")
            pass
    
    def determine_sprite(self, angles, state):
        if state != "tricking":
            sprite_rect = pygame.Rect(0, 0, 64, 64)
            sprite = self.sprite_map.subsurface(sprite_rect)
            return sprite
        
        #Round angles to nearest 15 degrees and normalize to 0-360
        #Get sprite from sprite map
        #Return sprite location
        rounded_angles = angles.copy()

        for i, angle in rounded_angles.items():
            angle = angle % 360
            normalized_angle = int(round(angle / 15) * 15)
            rounded_angles[i] = normalized_angle

        key = f"{rounded_angles['x']}_{rounded_angles['y']}_{rounded_angles['z']}"
        #Get the sprite closest to the corrected angle
        row, column = 0, 0
        closest_key = None
        min_distance = float('inf')
        for k in self.sprite_metadata.keys():
            kx, ky, kz = map(int, k.split("_"))
            distance = ((rounded_angles['x'] - kx) ** 2 + (rounded_angles['y'] - ky) ** 2 + (rounded_angles['z'] - kz) ** 2) ** 0.5
            if distance < min_distance:
                min_distance = distance
                closest_key = k
        if closest_key:
            row, column = self.sprite_metadata[closest_key]['row'], self.sprite_metadata[closest_key]['col']
        
        sprite_rect = pygame.Rect(column * 64, row * 64, 64, 64)
        sprite = self.sprite_map.subsurface(sprite_rect)
        #print(f"angle: {rounded_angles}, row: {row}, column: {column}")
        return sprite



    