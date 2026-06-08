"""Main game logic and state management."""

import pygame
from config import *
from src.player import Player
from src.level import Level
from src.ui import UI


class Game:
    """Main game class that manages game state and logic."""
    
    def __init__(self, screen):
        """Initialize the game.
        
        Args:
            screen: Pygame display surface
        """
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False
        self.game_over = False
        self.score = 0
        self.current_speed = GAME_SPEED
        
        # Initialize game objects
        self.player = Player(SCREEN_WIDTH // 4, SCREEN_HEIGHT // 2)
        self.level = Level()
        self.ui = UI()
    
    def handle_key_down(self, event):
        """Handle key press events.
        
        Args:
            event: Pygame key event
        """
        if event.key == pygame.K_SPACE:
            if not self.game_over:
                self.player.jump()
        elif event.key == pygame.K_p:
            self.paused = not self.paused
    
    def handle_key_up(self, event):
        """Handle key release events.
        
        Args:
            event: Pygame key event
        """
        if event.key == pygame.K_SPACE:
            self.player.stop_jump()
    
    def handle_mouse_down(self, event):
        """Handle mouse button press.
        
        Args:
            event: Pygame mouse event
        """
        if not self.game_over:
            self.player.jump()
    
    def handle_mouse_up(self, event):
        """Handle mouse button release.
        
        Args:
            event: Pygame mouse event
        """
        self.player.stop_jump()
    
    def update(self, dt):
        """Update game state.
        
        Args:
            dt: Delta time in seconds
        """
        if not self.paused and not self.game_over:
            # Update player
            self.player.update(dt)
            
            # Update level
            self.level.update(dt, self.current_speed)
            
            # Check collisions
            if self.level.check_collision(self.player):
                self.game_over = True
            
            # Increase score and speed
            self.score += int(self.current_speed)
            self.current_speed = min(self.current_speed + GAME_SPEED_INCREASE * dt, MAX_GAME_SPEED)
    
    def render(self):
        """Render the game."""
        self.screen.fill(COLOR_BACKGROUND)
        
        # Draw level
        self.level.draw(self.screen)
        
        # Draw player
        self.player.draw(self.screen)
        
        # Draw UI
        self.ui.draw_score(self.screen, self.score)
        self.ui.draw_speed(self.screen, self.current_speed)
        
        if self.paused:
            self.ui.draw_paused(self.screen)
        
        if self.game_over:
            self.ui.draw_game_over(self.screen, self.score)
