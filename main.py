#!/usr/bin/env python3
"""Main entry point for Geometry Dash game."""

import pygame
import sys
from config import *
from src.game import Game


def main():
    """Initialize and run the game."""
    pygame.init()
    
    # Create game window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Free Geometry Dash")
    
    # Create game instance
    game = Game(screen)
    
    # Game loop
    clock = pygame.time.Clock()
    running = True
    
    while running:
        dt = clock.tick(FPS) / 1000.0  # Delta time in seconds
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                game.handle_key_down(event)
            if event.type == pygame.KEYUP:
                game.handle_key_up(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                game.handle_mouse_down(event)
            if event.type == pygame.MOUSEBUTTONUP:
                game.handle_mouse_up(event)
        
        # Update game state
        game.update(dt)
        
        # Render
        game.render()
        pygame.display.flip()
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
