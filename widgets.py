"""
Advanced Custom Widgets for AI Dashboard
Cards, indicators, meters, and other UI components
"""

import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont
import io
from themes import theme_manager
from animations import PulseAnimation, GlowAnimation


class ModernCard(ctk.CTkFrame):
    """Modern card widget with gradient and glow effect"""
    
    def __init__(self, master, title="", value="", icon_char="●", **kwargs):
        super().__init__(master, **kwargs)
        
        self.title = title
        self.value = value
        self.icon_char = icon_char
        self.theme = theme_manager.get_theme()
        
        # Configure frame
        self.configure(
            fg_color=self.theme.bg_secondary,
            corner_radius=15,
            border_width=2,
            border_color=self.theme.accent_primary
        )
        
        # Create inner layout
        self._create_widgets()
    
    def _create_widgets(self):
        """Create card widgets"""
        # Icon and title frame
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="both", padx=15, pady=(15, 10))
        
        # Icon
        icon_label = ctk.CTkLabel(
            header_frame,
            text=self.icon_char,
            font=("Segoe UI", 20, "bold"),
            text_color=self.theme.accent_primary
        )
        icon_label.pack(side="left", padx=(0, 10))
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text=self.title,
            font=("Segoe UI", 11, "bold"),
            text_color=self.theme.text_secondary
        )
        title_label.pack(side="left", fill="both", expand=True)
        
        # Value
        self.value_label = ctk.CTkLabel(
            self,
            text=self.value,
            font=("Poppins", 24, "bold"),
            text_color=self.theme.accent_primary
        )
        self.value_label.pack(fill="both", padx=15, pady=(0, 15))
    
    def update_value(self, value):
        """Update card value"""
        self.value = str(value)
        self.value_label.configure(text=self.value)
    
    def set_accent_color(self, color):
        """Set accent color"""
        self.configure(border_color=color)
        self.value_label.configure(text_color=color)


class StatusIndicator(ctk.CTkFrame):
    """Status indicator with animated dot"""
    
    def __init__(self, master, label="Status", status="active", **kwargs):
        super().__init__(master, **kwargs)
        
        self.label = label
        self.status = status
        self.theme = theme_manager.get_theme()
        self.pulse_animation = PulseAnimation(min_scale=0.8, max_scale=1.0, duration=0.8)
        
        self.configure(fg_color="transparent")
        self._create_widgets()
    
    def _create_widgets(self):
        """Create indicator widgets"""
        # Dot
        self.dot = ctk.CTkLabel(
            self,
            text="●",
            font=("Arial", 12),
            text_color=self._get_status_color()
        )
        self.dot.pack(side="left", padx=(0, 10))
        
        # Label
        status_label = ctk.CTkLabel(
            self,
            text=self.label,
            font=("Segoe UI", 11),
            text_color=self.theme.text_secondary
        )
        status_label.pack(side="left", fill="both", expand=True)
    
    def _get_status_color(self):
        """Get color based on status"""
        colors = {
            "active": self.theme.status_active,
            "inactive": self.theme.status_inactive,
            "warning": self.theme.status_warning,
        }
        return colors.get(self.status, self.theme.status_inactive)
    
    def set_status(self, status):
        """Set status"""
        self.status = status
        self.dot.configure(text_color=self._get_status_color())
    
    def update_animation(self):
        """Update animation"""
        pass  # Animation handled by parent widget


class ProgressRing(ctk.CTkFrame):
    """Circular progress indicator"""
    
    def __init__(self, master, size=80, progress=0, color=None, **kwargs):
        super().__init__(master, **kwargs)
        
        self.size = size
        self.progress = progress
        self.color = color or theme_manager.get_theme().accent_primary
        self.theme = theme_manager.get_theme()
        
        self.configure(fg_color="transparent", width=size, height=size)
        self._create_canvas()
    
    def _create_canvas(self):
        """Create progress ring canvas"""
        self.canvas = ctk.CTkCanvas(
            self,
            width=self.size,
            height=self.size,
            bg=self.theme.bg_primary,
            highlightthickness=0,
            border=0
        )
        self.canvas.pack()
        self.draw_progress()
    
    def draw_progress(self):
        """Draw progress ring"""
        self.canvas.delete("all")
        
        # Draw background circle
        margin = 5
        self.canvas.create_oval(
            margin, margin,
            self.size - margin, self.size - margin,
            outline=self.theme.bg_tertiary,
            width=3
        )
        
        # Draw progress arc
        angle = self.progress * 360
        self.canvas.create_arc(
            margin, margin,
            self.size - margin, self.size - margin,
            start=90,
            extent=-angle,
            outline=self.color,
            width=3,
            style="arc"
        )
        
        # Draw percentage text
        percentage = int(self.progress * 100)
        self.canvas.create_text(
            self.size / 2, self.size / 2,
            text=f"{percentage}%",
            font=("Segoe UI", 14, "bold"),
            fill=self.color
        )
    
    def set_progress(self, progress):
        """Set progress (0-1)"""
        self.progress = max(0, min(1, progress))
        self.draw_progress()


class ModernSwitch(ctk.CTkFrame):
    """Modern toggle switch"""
    
    def __init__(self, master, text="", command=None, **kwargs):
        super().__init__(master, **kwargs)
        
        self.text = text
        self.is_enabled = False
        self.command = command
        self.theme = theme_manager.get_theme()
        
        self.configure(fg_color="transparent")
        self._create_widgets()
    
    def _create_widgets(self):
        """Create switch widgets"""
        # Label
        if self.text:
            label = ctk.CTkLabel(
                self,
                text=self.text,
                font=("Segoe UI", 11),
                text_color=self.theme.text_secondary
            )
            label.pack(side="left", padx=(0, 15))
        
        # Switch button
        self.switch = ctk.CTkSwitch(
            self,
            text="",
            command=self._on_toggle,
            fg_color=self.theme.bg_tertiary,
            progress_color=self.theme.accent_primary,
            button_color=self.theme.accent_primary,
            button_hover_color=self.theme.accent_secondary
        )
        self.switch.pack(side="left")
    
    def _on_toggle(self):
        """Handle toggle"""
        self.is_enabled = self.switch.get()
        if self.command:
            self.command(self.is_enabled)
    
    def get(self):
        """Get switch state"""
        return self.is_enabled
    
    def set(self, value):
        """Set switch state"""
        self.is_enabled = value
        self.switch.select() if value else self.switch.deselect()


class GradientLabel(ctk.CTkLabel):
    """Label with gradient effect"""
    
    def __init__(self, master, text="", colors=None, **kwargs):
        super().__init__(master, text=text, **kwargs)
        
        self.colors = colors or ["#38BDF8", "#8B5CF6"]
        self.text_content = text


class AnimatedGlowBorder(ctk.CTkFrame):
    """Frame with animated glowing border"""
    
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.theme = theme_manager.get_theme()
        self.glow_animation = GlowAnimation()
        
        self.configure(
            fg_color=self.theme.bg_secondary,
            border_width=2,
            border_color=self.theme.accent_primary,
            corner_radius=15
        )
    
    def update_glow(self):
        """Update glow effect"""
        # In production, this would adjust the border based on animation
        pass


class DataCard(ctk.CTkFrame):
    """Card for displaying data with icon"""
    
    def __init__(self, master, label="", icon="", value="", unit="", **kwargs):
        super().__init__(master, **kwargs)
        
        self.label = label
        self.icon = icon
        self.value = value
        self.unit = unit
        self.theme = theme_manager.get_theme()
        
        self.configure(
            fg_color=self.theme.bg_secondary,
            corner_radius=12,
            border_width=1,
            border_color=self.theme.accent_primary
        )
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create card widgets"""
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=12, pady=(12, 8))
        
        # Icon
        if self.icon:
            icon_label = ctk.CTkLabel(
                header,
                text=self.icon,
                font=("Arial", 16),
                text_color=self.theme.accent_primary
            )
            icon_label.pack(side="left", padx=(0, 8))
        
        # Label
        label_widget = ctk.CTkLabel(
            header,
            text=self.label,
            font=("Segoe UI", 10),
            text_color=self.theme.text_secondary
        )
        label_widget.pack(side="left")
        
        # Value frame
        value_frame = ctk.CTkFrame(self, fg_color="transparent")
        value_frame.pack(fill="both", padx=12, pady=(0, 12))
        
        # Value
        self.value_label = ctk.CTkLabel(
            value_frame,
            text=self.value,
            font=("Poppins", 18, "bold"),
            text_color=self.theme.accent_primary
        )
        self.value_label.pack(side="left")
        
        # Unit
        if self.unit:
            unit_label = ctk.CTkLabel(
                value_frame,
                text=self.unit,
                font=("Segoe UI", 9),
                text_color=self.theme.text_tertiary
            )
            unit_label.pack(side="left", padx=(5, 0))
    
    def update_value(self, value):
        """Update card value"""
        self.value = str(value)
        self.value_label.configure(text=self.value)


class GestureHistoryItem(ctk.CTkFrame):
    """Item in gesture history"""
    
    def __init__(self, master, gesture="", timestamp="", confidence=0, **kwargs):
        super().__init__(master, **kwargs)
        
        self.gesture = gesture
        self.timestamp = timestamp
        self.confidence = confidence
        self.theme = theme_manager.get_theme()
        
        self.configure(
            fg_color=self.theme.bg_tertiary,
            corner_radius=8,
            height=50
        )
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create history item widgets"""
        # Gesture name
        gesture_label = ctk.CTkLabel(
            self,
            text=self.gesture,
            font=("Segoe UI", 11, "bold"),
            text_color=self.theme.accent_primary
        )
        gesture_label.pack(side="left", padx=12, pady=8)
        
        # Time
        time_label = ctk.CTkLabel(
            self,
            text=self.timestamp,
            font=("Segoe UI", 9),
            text_color=self.theme.text_tertiary
        )
        time_label.pack(side="left", padx=(0, 12))
        
        # Confidence
        confidence_label = ctk.CTkLabel(
            self,
            text=f"{int(self.confidence*100)}%",
            font=("Segoe UI", 9, "bold"),
            text_color=self.theme.status_active
        )
        confidence_label.pack(side="right", padx=12, pady=8)
