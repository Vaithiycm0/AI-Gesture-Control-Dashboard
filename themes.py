"""
Modern Theme Management System
Provides multiple professional AI dashboard themes
"""

class Theme:
    """Base theme class"""
    def __init__(self):
        self.name = "Base"
        
        # Primary Colors
        self.bg_primary = "#0F172A"
        self.bg_secondary = "#1E293B"
        self.bg_tertiary = "#334155"
        
        # Accent Colors
        self.accent_primary = "#38BDF8"
        self.accent_secondary = "#8B5CF6"
        self.accent_success = "#22C55E"
        self.accent_warning = "#F59E0B"
        self.accent_error = "#EF4444"
        self.accent_info = "#06B6D4"
        
        # Text Colors
        self.text_primary = "#F1F5F9"
        self.text_secondary = "#CBD5E1"
        self.text_tertiary = "#94A3B8"
        
        # Status Colors
        self.status_active = "#10B981"
        self.status_inactive = "#6B7280"
        self.status_warning = "#F59E0B"
        
        # Glass Effect
        self.glass_alpha = 0.9
        self.glass_blur = 10


class CyberpunkTheme(Theme):
    """Cyberpunk theme with neon effects"""
    def __init__(self):
        super().__init__()
        self.name = "Cyberpunk"
        
        self.bg_primary = "#0a0e27"
        self.bg_secondary = "#16213e"
        self.bg_tertiary = "#1f3a52"
        
        self.accent_primary = "#00d4ff"  # Neon cyan
        self.accent_secondary = "#ff006e"  # Neon pink
        self.accent_success = "#00ff88"  # Neon green
        self.accent_warning = "#ffaa00"  # Neon orange
        self.accent_error = "#ff0055"  # Neon red
        self.accent_info = "#00d4ff"
        
        self.text_primary = "#ffffff"
        self.text_secondary = "#e0e0e0"
        self.text_tertiary = "#a0a0a0"


class NeonBlueTheme(Theme):
    """Neon blue AI theme"""
    def __init__(self):
        super().__init__()
        self.name = "Neon Blue"
        
        self.bg_primary = "#0d1b2a"
        self.bg_secondary = "#1b3a57"
        self.bg_tertiary = "#2a5f8d"
        
        self.accent_primary = "#00e5ff"  # Bright cyan
        self.accent_secondary = "#0077be"  # Deep blue
        self.accent_success = "#00ff41"
        self.accent_warning = "#ffb700"
        self.accent_error = "#ff6b6b"
        self.accent_info = "#00e5ff"
        
        self.text_primary = "#ffffff"
        self.text_secondary = "#d4e5f0"
        self.text_tertiary = "#7a9fb8"


class PurpleAITheme(Theme):
    """Purple AI assistant theme"""
    def __init__(self):
        super().__init__()
        self.name = "Purple AI"
        
        self.bg_primary = "#0f0a1f"
        self.bg_secondary = "#1a0f3d"
        self.bg_tertiary = "#2d1b5e"
        
        self.accent_primary = "#c77dff"  # Purple
        self.accent_secondary = "#e0aaff"  # Light purple
        self.accent_success = "#06ffa5"
        self.accent_warning = "#ffb703"
        self.accent_error = "#ff006e"
        self.accent_info = "#b5179e"
        
        self.text_primary = "#ffffff"
        self.text_secondary = "#e8d5ff"
        self.text_tertiary = "#9b7fb0"


class DarkGlassTheme(Theme):
    """Dark glass morphism theme"""
    def __init__(self):
        super().__init__()
        self.name = "Dark Glass"
        
        self.bg_primary = "#05071a"
        self.bg_secondary = "#0f1729"
        self.bg_tertiary = "#1a2332"
        
        self.accent_primary = "#38bdf8"
        self.accent_secondary = "#8b5cf6"
        self.accent_success = "#10b981"
        self.accent_warning = "#f59e0b"
        self.accent_error = "#ef4444"
        self.accent_info = "#06b6d4"
        
        self.text_primary = "#f8fafc"
        self.text_secondary = "#cbd5e1"
        self.text_tertiary = "#94a3b8"
        
        self.glass_alpha = 0.85


class ThemeManager:
    """Theme management system"""
    
    THEMES = {
        "default": Theme(),
        "cyberpunk": CyberpunkTheme(),
        "neon_blue": NeonBlueTheme(),
        "purple_ai": PurpleAITheme(),
        "dark_glass": DarkGlassTheme(),
    }
    
    def __init__(self, theme_name="default"):
        self.current_theme = self.THEMES.get(theme_name, self.THEMES["default"])
    
    def set_theme(self, theme_name):
        """Set the current theme"""
        if theme_name in self.THEMES:
            self.current_theme = self.THEMES[theme_name]
            return True
        return False
    
    def get_theme(self):
        """Get current theme"""
        return self.current_theme
    
    def get_theme_names(self):
        """Get all available theme names"""
        return list(self.THEMES.keys())
    
    def get_color(self, color_type):
        """Get a specific color from current theme"""
        theme = self.current_theme
        if hasattr(theme, color_type):
            return getattr(theme, color_type)
        return theme.text_primary


# Global theme manager instance
theme_manager = ThemeManager("cyberpunk")
