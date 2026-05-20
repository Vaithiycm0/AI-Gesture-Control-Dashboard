"""
Application Assets and Resources
Documentation for icons, images, and other assets
"""

# COLORS
COLORS = {
    # Cyberpunk Theme
    "cyberpunk": {
        "primary": "#0a0e27",
        "secondary": "#16213e",
        "accent": "#00d4ff",  # Neon cyan
    },
    
    # Neon Blue Theme
    "neon_blue": {
        "primary": "#0d1b2a",
        "secondary": "#1b3a57",
        "accent": "#00e5ff",  # Bright cyan
    },
    
    # Purple AI Theme
    "purple_ai": {
        "primary": "#0f0a1f",
        "secondary": "#1a0f3d",
        "accent": "#c77dff",  # Purple
    },
}

# UI ICONS (Unicode)
ICONS = {
    "camera": "📹",
    "gesture": "👆",
    "chart": "📊",
    "settings": "⚙️",
    "history": "📜",
    "screenshot": "📷",
    "theme": "🎨",
    "play": "▶️",
    "pause": "⏸️",
    "stop": "⏹️",
    "start": "🎬",
    "analytics": "📈",
    "dashboard": "📊",
    "ai": "🤖",
    "warning": "⚠️",
    "success": "✓",
    "error": "✕",
    "info": "ℹ️",
    "exit": "🚪",
    "save": "💾",
    "loading": "⏳",
    "refresh": "🔄",
    "cursor": "🖱️",
    "hand": "✋",
    "clock": "⏱️",
    "signal": "📶",
}

# ANIMATIONS
ANIMATIONS = {
    "fade_in": {
        "duration": 0.3,
        "easing": "ease_out_quad",
    },
    "fade_out": {
        "duration": 0.3,
        "easing": "ease_in_quad",
    },
    "slide_left": {
        "duration": 0.4,
        "easing": "ease_out_cubic",
    },
    "slide_right": {
        "duration": 0.4,
        "easing": "ease_out_cubic",
    },
    "pulse": {
        "duration": 1.0,
        "easing": "ease_in_out_cubic",
    },
    "glow": {
        "duration": 1.5,
        "easing": "ease_in_out_cubic",
    },
}

# FONT SIZES
FONT_SIZES = {
    "title": 16,
    "subtitle": 12,
    "body": 11,
    "small": 10,
    "tiny": 9,
    "large": 20,
    "xlarge": 32,
}

# FONT FAMILIES
FONTS = {
    "primary": "Poppins",
    "secondary": "Segoe UI",
    "monospace": "Courier New",
    "heading": "Montserrat",
}

# SPACING
SPACING = {
    "xs": 5,
    "sm": 10,
    "md": 15,
    "lg": 20,
    "xl": 30,
    "xxl": 40,
}

# BORDER RADIUS
BORDER_RADIUS = {
    "xs": 5,
    "sm": 8,
    "md": 12,
    "lg": 15,
    "xl": 20,
}

# OPACITY VALUES
OPACITY = {
    "low": 0.3,
    "medium": 0.6,
    "high": 0.85,
    "full": 1.0,
}

# STATUS COLORS
STATUS_COLORS = {
    "active": "#10B981",
    "inactive": "#6B7280",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "success": "#22C55E",
    "info": "#3B82F6",
}

# GESTURE NAMES
GESTURES = {
    "NONE": "No gesture detected",
    "POINT": "Pointing gesture",
    "CLICK": "Left click gesture",
    "SLIDE": "Slide gesture",
    "GRAB": "Grabbing gesture",
    "PALM": "Open palm",
    "PEACE": "Peace sign",
    "THUMBS_UP": "Thumbs up",
    "OK": "OK gesture",
    "WAVE": "Waving gesture",
}

# CAMERA RESOLUTIONS
CAMERA_RESOLUTIONS = {
    "LOW": (640, 480),
    "MEDIUM": (1280, 720),
    "HIGH": (1920, 1080),
}

# FPS TARGETS
FPS_TARGETS = {
    "LOW": 24,
    "NORMAL": 30,
    "HIGH": 60,
    "ULTRA": 120,
}

# DEFAULT THRESHOLDS
THRESHOLDS = {
    "MIN_CONFIDENCE": 0.1,
    "MAX_CONFIDENCE": 1.0,
    "DEFAULT_CONFIDENCE": 0.7,
    "MIN_TRACKING": 0.5,
    "MAX_TRACKING": 1.0,
}

# KEYBOARD SHORTCUTS
SHORTCUTS = {
    "start_camera": "<space>",
    "stop_camera": "<Escape>",
    "screenshot": "<ctrl-s>",
    "settings": "<ctrl-comma>",
    "theme": "<ctrl-t>",
    "fullscreen": "<F11>",
    "exit": "<alt-F4>",
}

# UI DIMENSIONS
DIMENSIONS = {
    "sidebar_width": 250,
    "header_height": 60,
    "footer_height": 40,
    "card_height": 100,
    "video_width": 640,
    "video_height": 480,
    "min_window_width": 1400,
    "min_window_height": 800,
    "default_window_width": 1800,
    "default_window_height": 1000,
}

# MESSAGES
MESSAGES = {
    "welcome": "Welcome to AI Vision Control Center",
    "camera_started": "Camera started successfully",
    "camera_stopped": "Camera stopped",
    "gesture_detected": "Gesture detected: {gesture}",
    "error_camera": "Error accessing camera",
    "error_gesture": "Error detecting gesture",
    "loading": "Loading...",
    "settings_saved": "Settings saved successfully",
    "screenshot_saved": "Screenshot saved",
}

print("[*] Assets module loaded successfully")
print(f"[*] {len(ICONS)} icons available")
print(f"[*] {len(COLORS)} color themes configured")
print(f"[*] {len(GESTURES)} gesture types defined")
