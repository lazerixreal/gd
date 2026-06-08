"""Player/sprite mechanics and physics."""

import pygame
from config import *
from src.physics import Physics


class Player(pygame.sprite.Sprite):
    """Player character with jump and physics mechanics."""
    
    def __init__(self, x, y):
        """Initialize the player.
        
        Args:
            x: Starting x position
            y: Starting y position
        """
        super().__init__()
        self.x = x
        self.y = y
        self.size = PLAYER_SIZE
        self.image = pygame.Surface((self.size, self.size))
        self.image.fill(COLOR_BLUE)
        self.rect = self.image.get_rect(center=(self.x, self.y))
        
        # Physics
        self.physics = Physics()
        self.velocity_y = 0
        self.jumping = False
        self.on_ground = True
    
    def jump(self):
        """Make the player jump."""
        if self.on_ground:
            self.velocity_y = -PLAYER_JUMP_FORCE
            self.jumping = True
            self.on_ground = False
    
    def stop_jump(self):
        """Stop the jump (reduce upward velocity)."""
        if self.jumping and self.velocity_y < 0:
            self.velocity_y *= 0.5
            self.jumping = False
    
    def update(self, dt):
        """Update player position and physics.
        
        Args:
            dt: Delta time in seconds
        """
        # Apply gravity
        self.velocity_y += PLAYER_GRAVITY
        self.velocity_y = min(self.velocity_y, PLAYER_MAX_FALL_SPEED)
        
        # Update position
        self.y += self.velocity_y
        
        # Keep player in bounds vertically
        if self.y + self.size // 2 >= SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT - self.size // 2
            self.velocity_y = 0
            self.on_ground = True
        elif self.y - self.size // 2 <= 0:
            self.y = self.size // 2
            self.velocity_y = 0
        
        self.rect.center = (self.x, self.y)
    
    def draw(self, screen):
        """Draw the player to the screen.
        
        Args:
            screen: Pygame display surface
        """
        screen.blit(self.image, self.rect)
    
    def get_rect(self):
        """Get player collision rectangle.
        
        Returns:
            Pygame rect object
        """
        return self.rect
