"""
Webcam Overlay Effects and Visualizations
Real-time visualization on webcam feed
"""

import cv2
import numpy as np
import time
from themes import theme_manager


class WebcamOverlay:
    """Base webcam overlay"""
    
    def __init__(self):
        self.theme = theme_manager.get_theme()
        self.start_time = time.time()
    
    def _hex_to_bgr(self, hex_color):
        """Convert hex color to BGR"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (4, 2, 0))
    
    def apply(self, frame, gesture="None", confidence=0.0, fps=0, hand_landmarks=None):
        """Apply overlay to frame"""
        raise NotImplementedError


class ModernHUDOverlay(WebcamOverlay):
    """Modern HUD overlay with gestures and AI indicators"""
    
    def __init__(self):
        super().__init__()
        self.animation_time = 0
    
    def apply(self, frame, gesture="None", confidence=0.0, fps=0, hand_landmarks=None):
        """Apply HUD overlay"""
        self.animation_time += 0.016  # Assuming ~60 FPS
        h, w = frame.shape[:2]
        
        # Create overlay surface
        overlay = frame.copy()
        
        # Draw top status bar
        self._draw_status_bar(overlay, w, h, gesture, fps)
        
        # Draw gesture info
        self._draw_gesture_info(overlay, w, h, gesture, confidence)
        
        # Draw AI indicators
        self._draw_ai_indicators(overlay, w, h)
        
        # Draw scanning effect
        if gesture != "None":
            self._draw_scanning_effect(overlay, w, h)
        
        # Blend overlay
        alpha = 0.7
        result = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        return result
    
    def _draw_status_bar(self, frame, w, h, gesture, fps):
        """Draw top status bar"""
        # Background bar
        cv2.rectangle(frame, (0, 0), (w, 50), (15, 23, 42), -1)
        
        # Border
        accent_bgr = self._hex_to_bgr(self.theme.accent_primary)
        cv2.rectangle(frame, (0, 0), (w, 50), accent_bgr, 2)
        
        # FPS text
        fps_text = f"FPS: {int(fps)}"
        cv2.putText(frame, fps_text, (20, 35),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                   accent_bgr, 2)
        
        # AI ACTIVE indicator
        status_text = "● AI ACTIVE" if gesture != "None" else "● AI READY"
        status_color = (0, 255, 100) if gesture != "None" else (255, 165, 0)
        cv2.putText(frame, status_text, (w - 200, 35),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                   status_color, 2)
        
        # Time
        time_text = time.strftime("%H:%M:%S")
        cv2.putText(frame, time_text, (w - 150, 80),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                   (200, 200, 200), 1)
    
    def _draw_gesture_info(self, frame, w, h, gesture, confidence):
        """Draw gesture information"""
        if gesture == "None":
            return
        
        accent_bgr = self._hex_to_bgr(self.theme.accent_primary)
        
        # Background panel
        panel_h = 120
        cv2.rectangle(frame, (w - 300, 70), (w - 20, 70 + panel_h),
                     (30, 41, 59), -1)
        cv2.rectangle(frame, (w - 300, 70), (w - 20, 70 + panel_h),
                     accent_bgr, 2)
        
        # Gesture name
        cv2.putText(frame, "GESTURE", (w - 280, 95),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                   (200, 200, 200), 1)
        cv2.putText(frame, gesture, (w - 280, 125),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                   accent_bgr, 2)
        
        # Confidence
        conf_text = f"CONFIDENCE: {int(confidence * 100)}%"
        cv2.putText(frame, conf_text, (w - 280, 155),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                   (100, 255, 100), 1)
        
        # Draw confidence bar
        bar_width = 260
        bar_x = w - 290
        bar_y = 170
        bar_h = 8
        
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + bar_width, bar_y + bar_h),
                     (100, 100, 100), -1)
        
        filled_width = int(bar_width * confidence)
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + filled_width, bar_y + bar_h),
                     accent_bgr, -1)
    
    def _draw_ai_indicators(self, frame, w, h, ):
        """Draw AI status indicators"""
        status_color = self._hex_to_bgr(self.theme.accent_success)
        
        indicators = [
            "● Hand Tracking",
            "● Recognition Engine",
            "● Motion Analysis",
        ]
        
        start_y = h - 120
        for i, indicator in enumerate(indicators):
            y = start_y + i * 30
            cv2.putText(frame, indicator, (20, y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                       status_color, 1)
    
    def _draw_scanning_effect(self, frame, w, h):
        """Draw scanning animation effect"""
        accent_bgr = self._hex_to_bgr(self.theme.accent_primary)
        
        # Animated scanning lines
        line_count = 3
        line_height = int((h * 0.6) / line_count)
        
        for i in range(line_count):
            y = int(h * 0.2) + i * line_height
            
            # Calculate animation offset
            offset = int((self.animation_time * 100) % w)
            
            cv2.line(frame, (offset, y), (offset + 50, y),
                    accent_bgr, 2)


class CyberpunkOverlay(WebcamOverlay):
    """Cyberpunk style overlay"""
    
    def apply(self, frame, gesture="None", confidence=0.0, fps=0, hand_landmarks=None):
        """Apply cyberpunk overlay"""
        h, w = frame.shape[:2]
        overlay = frame.copy()
        
        # Neon cyan color
        neon_color = (0, 255, 255)  # Cyan in BGR
        
        # Draw corner brackets
        bracket_size = 50
        
        # Top-left
        cv2.line(overlay, (0, 0), (bracket_size, 0), neon_color, 3)
        cv2.line(overlay, (0, 0), (0, bracket_size), neon_color, 3)
        
        # Top-right
        cv2.line(overlay, (w - bracket_size, 0), (w, 0), neon_color, 3)
        cv2.line(overlay, (w, 0), (w, bracket_size), neon_color, 3)
        
        # Bottom-left
        cv2.line(overlay, (0, h - bracket_size), (0, h), neon_color, 3)
        cv2.line(overlay, (0, h), (bracket_size, h), neon_color, 3)
        
        # Bottom-right
        cv2.line(overlay, (w - bracket_size, h), (w, h), neon_color, 3)
        cv2.line(overlay, (w, h - bracket_size), (w, h), neon_color, 3)
        
        # Draw info
        info_text = f"[{gesture}] | {int(confidence*100)}% | FPS: {int(fps)}"
        cv2.putText(overlay, info_text, (20, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                   neon_color, 2)
        
        alpha = 0.7
        result = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        return result


class MinimalOverlay(WebcamOverlay):
    """Minimal clean overlay"""
    
    def apply(self, frame, gesture="None", confidence=0.0, fps=0, hand_landmarks=None):
        """Apply minimal overlay"""
        h, w = frame.shape[:2]
        overlay = frame.copy()
        
        accent_bgr = self._hex_to_bgr(self.theme.accent_primary)
        
        # Simple info display
        if gesture != "None":
            info = f"{gesture} ({int(confidence*100)}%)"
            cv2.putText(overlay, info, (20, 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 1,
                       accent_bgr, 2)
        
        # FPS
        fps_text = f"FPS: {int(fps)}"
        cv2.putText(overlay, fps_text, (20, h - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                   accent_bgr, 1)
        
        alpha = 0.6
        result = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        return result


class OverlayManager:
    """Manage different overlay styles"""
    
    OVERLAYS = {
        "modern_hud": ModernHUDOverlay,
        "cyberpunk": CyberpunkOverlay,
        "minimal": MinimalOverlay,
    }
    
    def __init__(self, overlay_type="modern_hud"):
        self.overlay_type = overlay_type
        self.current_overlay = self.OVERLAYS.get(overlay_type, ModernHUDOverlay)()
    
    def set_overlay(self, overlay_type):
        """Set overlay type"""
        if overlay_type in self.OVERLAYS:
            self.current_overlay = self.OVERLAYS[overlay_type]()
            return True
        return False
    
    def apply_overlay(self, frame, gesture="None", confidence=0.0, fps=0, hand_landmarks=None):
        """Apply current overlay"""
        return self.current_overlay.apply(frame, gesture, confidence, fps, hand_landmarks)
