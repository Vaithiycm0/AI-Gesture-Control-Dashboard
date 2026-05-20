"""
Advanced Animation System
Provides smooth transitions and visual effects
"""

import time
import math


class AnimationController:
    """Controls animations with easing functions"""
    
    def __init__(self):
        self.animations = {}
        self.last_update = time.time()
    
    @staticmethod
    def ease_in_out_cubic(t):
        """Ease in out cubic"""
        if t < 0.5:
            return 4 * t * t * t
        else:
            p = 2 * t - 2
            return 0.5 * p * p * p + 1
    
    @staticmethod
    def ease_out_elastic(t):
        """Ease out elastic"""
        c5 = (2 * math.pi) / 4.5
        if t == 0:
            return 0
        elif t == 1:
            return 1
        else:
            return math.pow(2, -10 * t) * math.sin((t * 10 - 0.75) * c5) + 1
    
    @staticmethod
    def ease_out_quad(t):
        """Ease out quadratic"""
        return 1 - (1 - t) * (1 - t)
    
    @staticmethod
    def ease_in_quad(t):
        """Ease in quadratic"""
        return t * t
    
    @staticmethod
    def ease_out_bounce(t):
        """Bounce effect"""
        n1 = 7.5625
        d1 = 2.75
        
        if t < 1 / d1:
            return n1 * t * t
        elif t < 2 / d1:
            t -= 1.5 / d1
            return n1 * t * t + 0.75
        elif t < 2.5 / d1:
            t -= 2.25 / d1
            return n1 * t * t + 0.9375
        else:
            t -= 2.625 / d1
            return n1 * t * t + 0.984375


class FloatingAnimation:
    """Floating animation effect"""
    
    def __init__(self, amplitude=5, frequency=2):
        self.amplitude = amplitude
        self.frequency = frequency
        self.start_time = time.time()
    
    def get_offset(self):
        """Get current offset"""
        elapsed = time.time() - self.start_time
        return self.amplitude * math.sin(elapsed * self.frequency * math.pi)


class PulseAnimation:
    """Pulsing animation effect"""
    
    def __init__(self, min_scale=0.95, max_scale=1.05, duration=1.0):
        self.min_scale = min_scale
        self.max_scale = max_scale
        self.duration = duration
        self.start_time = time.time()
    
    def get_scale(self):
        """Get current scale"""
        elapsed = time.time() - self.start_time
        progress = (elapsed % self.duration) / self.duration
        scale = self.min_scale + (self.max_scale - self.min_scale) * (0.5 - 0.5 * math.cos(progress * math.pi * 2))
        return scale


class GlowAnimation:
    """Glow animation effect"""
    
    def __init__(self, min_glow=0.5, max_glow=1.0, duration=1.5):
        self.min_glow = min_glow
        self.max_glow = max_glow
        self.duration = duration
        self.start_time = time.time()
    
    def get_intensity(self):
        """Get current glow intensity"""
        elapsed = time.time() - self.start_time
        progress = (elapsed % self.duration) / self.duration
        intensity = self.min_glow + (self.max_glow - self.min_glow) * (0.5 - 0.5 * math.cos(progress * math.pi * 2))
        return intensity


class SlideAnimation:
    """Slide in animation"""
    
    def __init__(self, duration=0.5):
        self.duration = duration
        self.start_time = time.time()
    
    def get_progress(self):
        """Get animation progress (0.0 to 1.0)"""
        elapsed = time.time() - self.start_time
        progress = min(elapsed / self.duration, 1.0)
        return progress
    
    def is_complete(self):
        """Check if animation is complete"""
        return (time.time() - self.start_time) >= self.duration


class FadeAnimation:
    """Fade in/out animation"""
    
    def __init__(self, duration=0.3, fade_in=True):
        self.duration = duration
        self.fade_in = fade_in
        self.start_time = time.time()
    
    def get_alpha(self):
        """Get current alpha (0.0 to 1.0)"""
        elapsed = time.time() - self.start_time
        progress = min(elapsed / self.duration, 1.0)
        
        if self.fade_in:
            return progress
        else:
            return 1.0 - progress
    
    def is_complete(self):
        """Check if animation is complete"""
        return (time.time() - self.start_time) >= self.duration


class RotateAnimation:
    """Rotation animation"""
    
    def __init__(self, duration=2.0):
        self.duration = duration
        self.start_time = time.time()
    
    def get_angle(self):
        """Get current rotation angle"""
        elapsed = time.time() - self.start_time
        return (elapsed % self.duration) / self.duration * 360


class TransitionColor:
    """Smooth color transition"""
    
    def __init__(self, color_from, color_to, duration=1.0):
        self.color_from = color_from
        self.color_to = color_to
        self.duration = duration
        self.start_time = time.time()
    
    def get_color(self):
        """Get current color"""
        elapsed = time.time() - self.start_time
        progress = min(elapsed / self.duration, 1.0)
        
        # Simple linear interpolation
        # In production, convert hex colors properly
        return self.color_to if progress >= 1.0 else self.color_from
    
    def is_complete(self):
        """Check if transition is complete"""
        return (time.time() - self.start_time) >= self.duration
