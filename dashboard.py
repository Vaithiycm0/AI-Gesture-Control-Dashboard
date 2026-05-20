"""
Dashboard Initialization and Startup
Handles splash screen and application startup
"""

import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageDraw
import time
from themes import theme_manager


class SplashScreen(ctk.CTkToplevel):
    """Futuristic splash/startup screen"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.theme = theme_manager.get_theme()
        
        # Window setup
        self.title("AI Vision - Initializing")
        self.geometry("600x400")
        self.configure(fg_color=self.theme.bg_primary)
        
        # Make it topmost
        self.attributes('-topmost', True)
        
        # Center window
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'+{x}+{y}')
        
        self._create_ui()
    
    def _create_ui(self):
        """Create splash screen UI"""
        # Main frame
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=40, pady=40)
        
        # Logo/Title
        title_label = ctk.CTkLabel(
            main_frame,
            text="🤖 AI VISION",
            font=("Poppins", 32, "bold"),
            text_color=self.theme.accent_primary
        )
        title_label.pack(pady=(20, 10))
        
        subtitle = ctk.CTkLabel(
            main_frame,
            text="Advanced Control Center",
            font=("Segoe UI", 14),
            text_color=self.theme.text_secondary
        )
        subtitle.pack(pady=(0, 40))
        
        # Status text
        self.status_label = ctk.CTkLabel(
            main_frame,
            text="Initializing AI Engine...",
            font=("Segoe UI", 11),
            text_color=self.theme.text_secondary
        )
        self.status_label.pack(pady=(20, 10))
        
        # Progress bar
        self.progress = ctk.CTkProgressBar(
            main_frame,
            width=400,
            height=8,
            fg_color=self.theme.bg_tertiary,
            progress_color=self.theme.accent_primary
        )
        self.progress.pack(pady=20)
        self.progress.set(0)
        
        # Tasks
        self.tasks = [
            "Loading Computer Vision Engine...",
            "Initializing Hand Detection...",
            "Starting Gesture Recognition...",
            "Setting Up Dashboard UI...",
            "Connecting to Webcam...",
        ]
        
        # Animate startup
        self.animate_startup()
    
    def animate_startup(self):
        """Animate startup sequence"""
        for i, task in enumerate(self.tasks):
            self.status_label.configure(text=task)
            progress = (i + 1) / len(self.tasks)
            self.progress.set(progress)
            self.update()
            time.sleep(0.4)
        
        # Final message
        self.status_label.configure(text="Dashboard Ready! ✓")
        self.progress.set(1.0)
        self.update()
        time.sleep(1)
        self.destroy()


class DashboardConfig:
    """Dashboard configuration and preferences"""
    
    def __init__(self):
        self.window_geometry = "1800x1000"
        self.min_window_size = (1400, 800)
        self.theme = "cyberpunk"
        self.camera_resolution = (1280, 720)
        self.detection_confidence = 0.7
        self.overlay_type = "modern_hud"
        self.show_splash = True
        self.enable_animations = True
        self.fps_target = 60
        self.save_screenshots = True
        self.history_max_items = 50
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "window_geometry": self.window_geometry,
            "min_window_size": self.min_window_size,
            "theme": self.theme,
            "camera_resolution": self.camera_resolution,
            "detection_confidence": self.detection_confidence,
            "overlay_type": self.overlay_type,
            "show_splash": self.show_splash,
            "enable_animations": self.enable_animations,
            "fps_target": self.fps_target,
            "save_screenshots": self.save_screenshots,
            "history_max_items": self.history_max_items,
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create from dictionary"""
        config = cls()
        for key, value in data.items():
            if hasattr(config, key):
                setattr(config, key, value)
        return config


class DashboardState:
    """Maintains dashboard application state"""
    
    def __init__(self):
        self.camera_running = False
        self.current_gesture = "None"
        self.current_confidence = 0.0
        self.current_fps = 0
        self.frame_count = 0
        self.total_gestures_detected = 0
        self.start_time = time.time()
        self.gesture_history = []
    
    def reset(self):
        """Reset state"""
        self.camera_running = False
        self.current_gesture = "None"
        self.current_confidence = 0.0
        self.current_fps = 0
        self.frame_count = 0
        self.total_gestures_detected = 0
        self.start_time = time.time()
        self.gesture_history = []
    
    def get_uptime(self):
        """Get application uptime"""
        return time.time() - self.start_time


class PerformanceMonitor:
    """Monitor application performance"""
    
    def __init__(self):
        self.frame_times = []
        self.gesture_detection_times = []
        self.max_history = 100
        self.start_time = time.time()
    
    def add_frame_time(self, time_ms):
        """Add frame processing time"""
        self.frame_times.append(time_ms)
        if len(self.frame_times) > self.max_history:
            self.frame_times.pop(0)
    
    def add_detection_time(self, time_ms):
        """Add gesture detection time"""
        self.gesture_detection_times.append(time_ms)
        if len(self.gesture_detection_times) > self.max_history:
            self.gesture_detection_times.pop(0)
    
    def get_avg_frame_time(self):
        """Get average frame time"""
        if not self.frame_times:
            return 0
        return sum(self.frame_times) / len(self.frame_times)
    
    def get_avg_detection_time(self):
        """Get average detection time"""
        if not self.gesture_detection_times:
            return 0
        return sum(self.gesture_detection_times) / len(self.gesture_detection_times)
    
    def get_stats(self):
        """Get performance statistics"""
        return {
            "avg_frame_time_ms": self.get_avg_frame_time(),
            "avg_detection_time_ms": self.get_avg_detection_time(),
            "total_frames": len(self.frame_times),
            "uptime_seconds": time.time() - self.start_time,
        }


class NotificationManager:
    """Manage notifications and alerts"""
    
    def __init__(self, dashboard):
        self.dashboard = dashboard
        self.notifications = []
    
    def show_notification(self, title, message, notification_type="info"):
        """Show notification"""
        if notification_type == "info":
            messagebox.showinfo(title, message)
        elif notification_type == "warning":
            messagebox.showwarning(title, message)
        elif notification_type == "error":
            messagebox.showerror(title, message)
        elif notification_type == "success":
            messagebox.showinfo(title, message)
    
    def add_notification(self, title, message, duration=3):
        """Add timed notification"""
        notification = {
            "title": title,
            "message": message,
            "duration": duration,
            "timestamp": time.time(),
        }
        self.notifications.append(notification)
    
    def get_active_notifications(self):
        """Get currently active notifications"""
        current_time = time.time()
        active = []
        
        for notif in self.notifications:
            if current_time - notif["timestamp"] < notif["duration"]:
                active.append(notif)
        
        self.notifications = active
        return active
