"""
Real-time Charts and Analytics
Live data visualization for FPS, confidence, and gestures
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import customtkinter as ctk
from collections import deque
from themes import theme_manager


class LiveChart:
    """Base live chart"""
    
    def __init__(self, parent, title="", max_points=100):
        self.parent = parent
        self.title = title
        self.max_points = max_points
        self.theme = theme_manager.get_theme()
        
        # Data
        self.timestamps = deque(maxlen=max_points)
        self.values = deque(maxlen=max_points)
        
        # Create figure
        self.figure, self.ax = plt.subplots(
            figsize=(5, 3),
            facecolor=self.theme.bg_secondary
        )
        
        self._setup_figure()
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, parent)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
    
    def _setup_figure(self):
        """Setup figure style"""
        self.ax.set_facecolor(self.theme.bg_primary)
        self.ax.grid(True, alpha=0.2, color=self.theme.text_tertiary)
        self.ax.set_title(self.title, color=self.theme.text_primary, fontsize=12, fontweight='bold')
        self.ax.tick_params(colors=self.theme.text_secondary)
        
        # Spines
        for spine in self.ax.spines.values():
            spine.set_color(self.theme.accent_primary)
            spine.set_linewidth(1)
    
    def add_point(self, value):
        """Add data point"""
        self.timestamps.append(len(self.values))
        self.values.append(value)
        self.update_chart()
    
    def update_chart(self):
        """Update chart display"""
        raise NotImplementedError
    
    def clear(self):
        """Clear chart data"""
        self.timestamps.clear()
        self.values.clear()


class FPSChart(LiveChart):
    """Real-time FPS chart"""
    
    def __init__(self, parent):
        super().__init__(parent, title="FPS Monitor", max_points=60)
    
    def update_chart(self):
        """Update FPS chart"""
        self.ax.clear()
        self._setup_figure()
        
        if len(self.values) > 0:
            self.ax.plot(list(self.values), color=self.theme.accent_primary, linewidth=2, label='FPS')
            self.ax.fill_between(range(len(self.values)), self.values, alpha=0.3, color=self.theme.accent_primary)
            
            # Add average line
            avg = sum(self.values) / len(self.values)
            self.ax.axhline(y=avg, color=self.theme.accent_secondary, linestyle='--', linewidth=1, alpha=0.7, label=f'Avg: {int(avg)} FPS')
            
            self.ax.set_ylabel("FPS", color=self.theme.text_secondary)
            self.ax.set_ylim(0, 60)
            self.ax.legend(loc='upper left', facecolor=self.theme.bg_secondary, edgecolor=self.theme.accent_primary)
        
        self.canvas.draw_idle()


class ConfidenceChart(LiveChart):
    """Confidence score chart"""
    
    def __init__(self, parent):
        super().__init__(parent, title="Detection Confidence", max_points=100)
    
    def update_chart(self):
        """Update confidence chart"""
        self.ax.clear()
        self._setup_figure()
        
        if len(self.values) > 0:
            # Convert to percentages
            percentages = [v * 100 for v in self.values]
            
            self.ax.plot(percentages, color=self.theme.accent_success, linewidth=2, label='Confidence')
            self.ax.fill_between(range(len(percentages)), percentages, alpha=0.3, color=self.theme.accent_success)
            
            self.ax.set_ylabel("Confidence %", color=self.theme.text_secondary)
            self.ax.set_ylim(0, 100)
            self.ax.axhline(y=80, color=self.theme.accent_warning, linestyle=':', linewidth=1, alpha=0.5)
            
            self.ax.legend(loc='upper left', facecolor=self.theme.bg_secondary, edgecolor=self.theme.accent_primary)
        
        self.canvas.draw_idle()


class GestureActivityChart(LiveChart):
    """Gesture activity distribution"""
    
    def __init__(self, parent):
        super().__init__(parent, title="Gesture Activity", max_points=100)
        self.gesture_counts = {}
    
    def add_gesture(self, gesture_name):
        """Add gesture activity"""
        if gesture_name != "None":
            self.gesture_counts[gesture_name] = self.gesture_counts.get(gesture_name, 0) + 1
            self.update_chart()
    
    def update_chart(self):
        """Update gesture chart"""
        self.ax.clear()
        self._setup_figure()
        
        if self.gesture_counts:
            # Sort by count
            gestures = sorted(self.gesture_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            names, counts = zip(*gestures)
            
            colors = [
                self.theme.accent_primary,
                self.theme.accent_secondary,
                self.theme.accent_success,
                self.theme.accent_warning,
                self.theme.accent_error,
            ]
            
            bars = self.ax.bar(range(len(names)), counts, color=colors[:len(names)], edgecolor=self.theme.accent_primary, linewidth=1)
            
            self.ax.set_xticks(range(len(names)))
            self.ax.set_xticklabels(names, rotation=45, ha='right')
            self.ax.set_ylabel("Count", color=self.theme.text_secondary)
            
            # Add value labels on bars
            for bar, count in zip(bars, counts):
                height = bar.get_height()
                self.ax.text(bar.get_x() + bar.get_width()/2., height,
                           f'{int(count)}',
                           ha='center', va='bottom', color=self.theme.text_primary, fontsize=9)
        
        self.canvas.draw_idle()


class PerformanceMetricsChart(LiveChart):
    """System performance metrics"""
    
    def __init__(self, parent):
        super().__init__(parent, title="Performance Metrics", max_points=60)
        self.detection_times = deque(maxlen=60)
    
    def add_detection_time(self, time_ms):
        """Add detection time"""
        self.detection_times.append(time_ms)
        self.update_chart()
    
    def update_chart(self):
        """Update performance chart"""
        self.ax.clear()
        self._setup_figure()
        
        if len(self.detection_times) > 0:
            self.ax.plot(list(self.detection_times), color=self.theme.accent_info, linewidth=2, label='Detection Time (ms)')
            self.ax.fill_between(range(len(self.detection_times)), self.detection_times, alpha=0.3, color=self.theme.accent_info)
            
            self.ax.set_ylabel("Time (ms)", color=self.theme.text_secondary)
            self.ax.set_ylim(0, max(self.detection_times) * 1.2 if self.detection_times else 100)
            
            self.ax.legend(loc='upper left', facecolor=self.theme.bg_secondary, edgecolor=self.theme.accent_primary)
        
        self.canvas.draw_idle()


class ChartPanel(ctk.CTkFrame):
    """Panel containing multiple charts"""
    
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.theme = theme_manager.get_theme()
        self.configure(fg_color=self.theme.bg_primary)
        
        # Create chart frames
        charts_frame = ctk.CTkFrame(self, fg_color="transparent")
        charts_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # FPS Chart
        fps_frame = ctk.CTkFrame(charts_frame, fg_color=self.theme.bg_secondary, corner_radius=10)
        fps_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        self.fps_chart = FPSChart(fps_frame)
        
        # Confidence Chart
        conf_frame = ctk.CTkFrame(charts_frame, fg_color=self.theme.bg_secondary, corner_radius=10)
        conf_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        self.confidence_chart = ConfidenceChart(conf_frame)
        
        # Gesture Activity
        gesture_frame = ctk.CTkFrame(charts_frame, fg_color=self.theme.bg_secondary, corner_radius=10)
        gesture_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        self.gesture_chart = GestureActivityChart(gesture_frame)
    
    def update_fps(self, fps):
        """Update FPS data"""
        self.fps_chart.add_point(fps)
    
    def update_confidence(self, confidence):
        """Update confidence data"""
        self.confidence_chart.add_point(confidence)
    
    def add_gesture(self, gesture_name):
        """Add gesture to activity chart"""
        self.gesture_chart.add_gesture(gesture_name)
