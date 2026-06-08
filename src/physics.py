"""Physics engine for the game."""

from config import *


class Physics:
    """Simple physics engine for gravity and collisions."""
    
    def __init__(self):
        """Initialize the physics engine."""
        self.gravity = PLAYER_GRAVITY
        self.max_fall_speed = PLAYER_MAX_FALL_SPEED
    
    def apply_gravity(self, velocity_y, dt):
        """Apply gravity to vertical velocity.
        
        Args:
            velocity_y: Current vertical velocity
            dt: Delta time in seconds
        
        Returns:
            Updated vertical velocity
        """
        velocity_y += self.gravity * dt
        return min(velocity_y, self.max_fall_speed)
    
    def calculate_jump_height(self, jump_force):
        """Calculate maximum jump height from jump force.
        
        Args:
            jump_force: Initial jump force
        
        Returns:
            Maximum height reached
        """
        return (jump_force ** 2) / (2 * self.gravity)
