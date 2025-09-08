# main.py
# This file is the main file for the project.
# Purpose: To run the project and handle the main loop.
# Main Loop: Connect to the sensor, convert the data, process the data, analyze the data, and visualize the data.

# import the necessary libraries
import pygame   
import sys
import config
from sensorConnector import SensorConnector
from dataConverter import DataConverter
from dataProcessor import DataProcessor
from dataAnalyzer import DataAnalyzer
from visualizer import Visualizer
from soundHandler import SoundHandler
from trickHandler import TrickHandler

running = False
connecting = False
playing = False

raw_gyro = {'x': 0, 'y': 0, 'z': 0}
raw_angles = {'x': 0, 'y': 0, 'z': 0}

gyro = {'x': 0, 'y': 0, 'z': 0}
angles = {'x': 0, 'y': 0, 'z': 0}

# Initialize the program
def run():
    sensor = SensorConnector()
    dataConverter = DataConverter()
    dataProcessor = DataProcessor()
    dataAnalyzer = DataAnalyzer()
    visualizer = Visualizer()
    soundHandler = SoundHandler()
    trickHandler = TrickHandler()

    # Initialize the pygame display
    pygame.init()
    screen = pygame.display.set_mode(
    (config.SCREEN_WIDTH, config.SCREEN_HEIGHT),
    pygame.FULLSCREEN | pygame.NOFRAME,
    display=1
)

    pygame.display.set_caption("Gyroskate")
    clock = pygame.time.Clock()
    
    # Menu
    font_title = pygame.font.SysFont("Franklin Gothic", 60, bold=True)
    font_sub = pygame.font.SysFont("Franklin Gothic", 36)
    title_text = font_title.render("Welcome to gyroskate", True, config.COLOR_SCHEME["TextPrimary"])
    sub1_text = font_sub.render("1) Connect USB Serial", True, config.COLOR_SCHEME["ButtonDanger"])
    sub2_text = font_sub.render("2) Turn on Sensor", True, config.COLOR_SCHEME["ButtonDanger"])
    start_text = font_sub.render("[Enter to start game]", True, config.COLOR_SCHEME["ButtonSuccess"])

    # Background
    screen.fill((0, 0, 0))
    title_rect = title_text.get_rect(center=(config.SCREEN_WIDTH//2, config.SCREEN_HEIGHT//2 - 60))
    sub1_rect = sub1_text.get_rect(center=(config.SCREEN_WIDTH//2, config.SCREEN_HEIGHT//2 + 10))
    sub2_rect = sub2_text.get_rect(center=(config.SCREEN_WIDTH//2, config.SCREEN_HEIGHT//2 + 50))
    start_rect = start_text.get_rect(center=(config.SCREEN_WIDTH//2, config.SCREEN_HEIGHT//2 + 90))

    pygame.display.flip()

    serial_found = False
    connected = False
    connecting = True
    previous_player_state = None

    while connecting:
        screen.blit(title_text, title_rect)
        screen.blit(sub1_text, sub1_rect)
        screen.blit(sub2_text, sub2_rect)

        if not serial_found:
            serial_found = sensor.find_serial()
            if serial_found:
                sub1_text = font_sub.render("1) Connect USB Serial", True, config.COLOR_SCHEME["ButtonSuccess"])
                screen.blit(sub1_text, sub1_rect)
                print(f"Serial found")

        if serial_found and not connected:
            connected = sensor.connect()
            if connected:
                sub2_text = font_sub.render("2) Turn on Sensor", True, config.COLOR_SCHEME["ButtonSuccess"])
                print(f"Connected to sensor")
                screen.blit(sub2_text, sub2_rect)
                screen.blit(start_text, start_rect)
            else:
                print(f"Failed to connect to sensor")
        elif not serial_found:
            print(f"No serial found")
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if serial_found and connected:
                        print(f"Starting game")
                        screen.fill((0, 0, 0))
                        connecting = False
                        playing = True

        pygame.display.flip()
        clock.tick(config.FPS)

    while playing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        screen.fill((0, 0, 0))
        data = sensor.get_data()
        if data is not None:
            
            converted_data = dataConverter.convert(data)
            if converted_data:
                raw_gyro = converted_data["gyro"]
                raw_angles = converted_data["angles"]
                processed_data = dataProcessor.process(converted_data)
                if processed_data:
                    gyro = processed_data["gyro"]
                    angles = processed_data["angles"]
                    analyzed_data = dataAnalyzer.analyze(processed_data)
                    player_state = analyzed_data

                    #Play sounds
                    if player_state == "tricking" and previous_player_state != "tricking":
                        soundHandler.playWheelRolling()
                        soundHandler.playPop()
                        trickHandler.start_trick()

                    elif player_state == "landed" and previous_player_state != "landed":
                        soundHandler.stopWheelRolling()
                        soundHandler.playLand()
                        trickHandler.end_trick()

                    trickHandler.update_trick(angles)
                    
                    previous_player_state = player_state

                    visualizer.visualize(processed_data, analyzed_data, screen)
    
        pygame.display.flip()
        clock.tick(config.FPS)
    
if __name__ == "__main__":
    try:
        run()
    except Exception as e:
        print(f"Error: {e}")
        print("Exiting...")
        sys.exit()
    


    