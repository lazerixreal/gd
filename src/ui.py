"""UI components for the game."""

import pygame
from config import *


class UI:
    """User interface elements."""
    
    def __init__(self):
        """Initialize UI."""
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
    
    def draw_score(self, screen, score):
        """Draw current score.
        
        Args:
            screen: Pygame display surface
            score: Current score value
        """
        score_text = self.font_small.render(f"Score: {score}", True, COLOR_WHITE)
        screen.blit(score_text, (20, 20))
    
    def draw_speed(self, screen, speed):
        """Draw current game speed.
        
        Args:
            screen: Pygame display surface
            speed: Current game speed
        """
        speed_text = self.font_small.render(f"Speed: {speed:.1f}x", True, COLOR_WHITE)
        screen.blit(speed_text, (20, 70))
    
    def draw_paused(self, screen):
        """Draw pause message.
        
        Args:
            screen: Pygame display surface
        """
        pause_text = self.font_large.render("PAUSED", True, COLOR_YELLOW)
        text_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(pause_text, text_rect)
    
    def draw_game_over(self, screen, score):
        """Draw game over message.
        
        Args:
            screen: Pygame display surface
            score: Final score
        """
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(COLOR_BLACK)
        screen.blit(overlay, (0, 0))
        
        # Game over text
        gameover_text = self.font_large.render("GAME OVER", True, COLOR_RED)
        gameover_rect = gameover_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        screen.blit(gameover_text, gameover_rect)
        
        # Final score
        score_text = self.font_medium.render(f"Final Score: {score}", True, COLOR_WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        screen.blit(score_text, score_rect)
