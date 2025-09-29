#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Psychology Experiment: Dog Image Reaction Time Test
Experiment Flow:
1. Display gray background with fixation cross for 3 seconds
2. Display dog image
3. Detect spacebar press and record reaction time
4. End experiment
"""

import pygame
import sys
import time
import requests
import io
from PIL import Image

# Initialize pygame
pygame.init()

# Set up fullscreen display
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
screen_width, screen_height = screen.get_size()
pygame.display.set_caption("Reaction Time Experiment")

# Define colors
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Set up fonts
font = pygame.font.Font(None, 48)
large_font = pygame.font.Font(None, 72)

def download_dog_image():
    """Download dog image from the internet"""
    try:
        # Use a public dog image API
        response = requests.get("https://dog.ceo/api/breeds/image/random")
        if response.status_code == 200:
            data = response.json()
            img_url = data['message']
            
            # Download the image
            img_response = requests.get(img_url)
            if img_response.status_code == 200:
                # Load image using PIL
                pil_image = Image.open(io.BytesIO(img_response.content))
                # Convert to RGB mode (if not already)
                if pil_image.mode != 'RGB':
                    pil_image = pil_image.convert('RGB')
                
                # Resize image to fit screen
                pil_image = pil_image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
                
                # Convert to pygame surface
                mode = pil_image.mode
                size = pil_image.size
                data = pil_image.tobytes()
                
                dog_image = pygame.image.fromstring(data, size, mode)
                return dog_image
    except Exception as e:
        print(f"Failed to download image: {e}")
    
    # If download fails, create a simple placeholder image
    placeholder = pygame.Surface((screen_width, screen_height))
    placeholder.fill((139, 69, 19))  # Brown background
    
    # Draw text on placeholder image
    text = large_font.render("Dog Image", True, WHITE)
    text_rect = text.get_rect(center=(screen_width//2, screen_height//2))
    placeholder.blit(text, text_rect)
    
    return placeholder

def draw_fixation_cross():
    """Draw fixation cross"""
    screen.fill(GRAY)
    
    # Draw cross
    cross_size = 30
    center_x, center_y = screen_width // 2, screen_height // 2
    
    # Horizontal line
    pygame.draw.line(screen, WHITE, 
                    (center_x - cross_size, center_y), 
                    (center_x + cross_size, center_y), 3)
    # Vertical line
    pygame.draw.line(screen, WHITE, 
                    (center_x, center_y - cross_size), 
                    (center_x, center_y + cross_size), 3)
    
    pygame.display.flip()

def show_instructions():
    """Show experiment instructions"""
    screen.fill(BLACK)
    
    instructions = [
        "Reaction Time Experiment",
        "",
        "Experiment Flow:",
        "1. Gray background with fixation cross will be shown for 3 seconds",
        "2. Then a dog image will be displayed",
        "3. When you see the dog image, press SPACEBAR immediately",
        "",
        "Press any key to start the experiment..."
    ]
    
    y_offset = screen_height // 2 - len(instructions) * 30
    
    for line in instructions:
        if line:
            text = font.render(line, True, WHITE)
            text_rect = text.get_rect(center=(screen_width // 2, y_offset))
            screen.blit(text, text_rect)
        y_offset += 60
    
    pygame.display.flip()
    
    # Wait for key press
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                else:
                    waiting = False

def show_results(reaction_time):
    """Show experiment results"""
    screen.fill(BLACK)
    
    result_text = f"Reaction Time: {reaction_time:.3f} seconds"
    
    # Display results
    text1 = large_font.render("Experiment Complete!", True, WHITE)
    text1_rect = text1.get_rect(center=(screen_width // 2, screen_height // 2 - 50))
    screen.blit(text1, text1_rect)
    
    text2 = font.render(result_text, True, WHITE)
    text2_rect = text2.get_rect(center=(screen_width // 2, screen_height // 2 + 20))
    screen.blit(text2, text2_rect)
    
    text3 = font.render("Press ESC to exit, SPACEBAR to restart", True, WHITE)
    text3_rect = text3.get_rect(center=(screen_width // 2, screen_height // 2 + 80))
    screen.blit(text3, text3_rect)
    
    pygame.display.flip()
    
    # Wait for user choice
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    return True  # Restart
    
    return False

def run_experiment():
    """Run the experiment"""
    # Phase 1: Display fixation cross for 3 seconds
    draw_fixation_cross()
    time.sleep(3)
    
    # Download and prepare dog image
    print("Preparing dog image...")
    dog_image = download_dog_image()
    
    # Phase 2: Display dog image and start timing
    screen.blit(dog_image, (0, 0))
    pygame.display.flip()
    
    # Record image display start time
    start_time = time.time()
    
    # Wait for spacebar press
    waiting_for_key = True
    reaction_time = None
    
    while waiting_for_key:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    # Record reaction time
                    end_time = time.time()
                    reaction_time = end_time - start_time
                    waiting_for_key = False
                    print(f"Reaction time: {reaction_time:.3f} seconds")
    
    return reaction_time

def main():
    """Main program"""
    clock = pygame.time.Clock()
    
    try:
        while True:
            # Show instructions
            show_instructions()
            
            # Run experiment
            reaction_time = run_experiment()
            
            # Show results
            restart = show_results(reaction_time)
            
            if not restart:
                break
                
    except KeyboardInterrupt:
        print("\nExperiment interrupted by user")
    except Exception as e:
        print(f"Error occurred during experiment: {e}")
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
