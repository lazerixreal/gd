"""Level management and platform generation."""

import pygame
import random
from config import *


class Platform(pygame.sprite.Sprite):
    """Platform obstacle in the game."""
    
    def __init__(self, x, y, width, height):
        """Initialize a platform.
        
        Args:
            x: X position
            y: Y position
            width: Platform width
            height: Platform height
        """
        super().__init__()
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.Surface((width, height))
        self.image.fill(COLOR_PLATFORM)
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
    
    def update(self, speed):
        """Update platform position based on game speed.
        
        Args:
            speed: Current game speed
        """
        self.x -= speed
        self.rect.x = self.x
    
    def draw(self, screen):
        """Draw the platform.
        
        Args:
            screen: Pygame display surface
        """
        screen.blit(self.image, self.rect)
    
    def is_off_screen(self):
        """Check if platform is off screen.
        
        Returns:
            True if platform is off screen, False otherwise
        """
        return self.x + self.width < 0


class Level:
    """Level management with platform generation."""
    
    def __init__(self):
        """Initialize the level."""
        self.platforms = []
        self.spikes = []
        self.platform_spacing = 150
        self.next_platform_x = SCREEN_WIDTH
        self.generate_initial_platforms()
    
    def generate_initial_platforms(self):
        """Generate initial platforms to fill the screen."""
        x = SCREEN_WIDTH
        while x < SCREEN_WIDTH + SCREEN_HEIGHT:
            y = random.randint(int(SCREEN_HEIGHT * 0.3), int(SCREEN_HEIGHT * 0.8))
            width = random.randint(60, 120)
            height = 20
            self.platforms.append(Platform(x, y, width, height))
            x += random.randint(120, 250)
    
    def update(self, dt, speed):
        """Update level platforms.
        
        Args:
            dt: Delta time in seconds
            speed: Current game speed
        """
        # Update all platforms
        for platform in self.platforms:
            platform.update(speed)
        
        # Remove off-screen platforms
        self.platforms = [p for p in self.platforms if not p.is_off_screen()]
        
        # Generate new platforms
        if self.platforms:
            last_platform = max(self.platforms, key=lambda p: p.x)
            if last_platform.x < SCREEN_WIDTH + SCREEN_HEIGHT * 0.5:
                x = last_platform.x + random.randint(120, 250)
                y = random.randint(int(SCREEN_HEIGHT * 0.3), int(SCREEN_HEIGHT * 0.8))
                width = random.randint(60, 120)
                height = 20
                self.platforms.append(Platform(x, y, width, height))
    
    def check_collision(self, player):
        """Check collision between player and platforms.
        
        Args:
            player: Player object
        
        Returns:
            True if collision detected, False otherwise
        """
        player_rect = player.get_rect()
        
        # Check collision with top or sides of platforms
        for platform in self.platforms:
            if player_rect.colliderect(platform.rect):
                # Check if player is falling onto platform
                if player.velocity_y > 0 and player_rect.bottom <= platform.rect.top + 10:
                    player.y = platform.rect.top - player.size // 2
                    player.velocity_y = 0
                    player.on_ground = True
                    return False
                else:
                    # Collision with sides or bottom
                    return True
        
        # Player fell off screen
        if player.y > SCREEN_HEIGHT:
            return True
        
        return False
    
    def draw(self, screen):
        """Draw all platforms.
        
        Args:
            screen: Pygame display surface
        """
        for platform in self.platforms:
            platform.draw(screen)
