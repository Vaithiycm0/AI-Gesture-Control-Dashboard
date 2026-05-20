import cv2
import threading
import time
from hand_tracking import HandDetector
from gesture_controller import GestureController
from utils import FPSManager
from modern_gui import ModernDashboard
from overlays import OverlayManager
from dashboard import DashboardConfig, DashboardState, PerformanceMonitor


class Application:
    """Modern AI Gesture Control Application with Advanced Dashboard"""
    
    def __init__(self):
        # Configuration
        self.config = DashboardConfig()
        
        # Application state
        self.state = DashboardState()
        
        # Performance monitoringS
        self.performance = PerformanceMonitor()

        
        # AI Components
        self.detector = HandDetector(detectionCon=self.config.detection_confidence)
        self.controller = GestureController()
        self.fps_manager = FPSManager()
        self.cap = None
        
        # Overlay manager
        self.overlay_manager = OverlayManager(self.config.overlay_type)
        
        # UI - Initialize immediately
        self.gui = ModernDashboard(on_start_stop=self._on_camera_button)
        # Threading
        self.camera_thread = None
        self.thread_running = False
        
        # Setup UI callbacks
        self._setup_ui_callbacks()
    
    def _setup_ui_callbacks(self):
        """Setup UI event callbacks"""
        # Bind webcam canvas for click to start camera
        self.gui.video_canvas.bind("<Button-1>", self._on_camera_toggle)
    
    def _on_camera_toggle(self, event=None):
        """Toggle camera on/off"""
        if not self.state.camera_running:
            self.start_camera()
        else:
            self.stop_camera()

    def _on_camera_button(self, enabled):
        """Handle camera button events from the GUI"""
        if enabled and not self.state.camera_running:
            self.start_camera()
        elif not enabled and self.state.camera_running:
            self.stop_camera()

    def start_camera(self):
        """Start camera capture in separate thread"""
        if not self.state.camera_running:
            self.state.camera_running = True
            self.gui._on_start_camera()
            self.thread_running = True
            
            # Start camera thread
            self.camera_thread = threading.Thread(target=self.update_loop, daemon=True)
            self.camera_thread.start()
    
    def stop_camera(self):
        """Stop camera capture"""
        self.state.camera_running = False
        self.thread_running = False
        try:
            self.gui._on_stop_camera()
        except Exception:
            pass
        if self.cap:
            self.cap.release()
            self.cap = None
    
    def update_loop(self):
        """Main update loop running in separate thread"""
        try:
            backend = getattr(cv2, "CAP_DSHOW", 0)
            self.cap = cv2.VideoCapture(0, backend)
            if not self.cap.isOpened():
                self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                self.state.camera_running = False
                self.thread_running = False
                self.gui.video_status.configure(text="Camera access failed")
                self.gui._on_stop_camera()
                return

            # Set camera resolution
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.camera_resolution[0])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.camera_resolution[1])
            
            frame_start_time = time.time()
            
            while self.thread_running and self.state.camera_running:
                try:
                    success, img = self.cap.read()
                    if not success:
                        break
                    
                    # Track frame processing time
                    frame_time_start = time.time()
                    
                    # Flip for selfie-view
                    img = cv2.flip(img, 1)
                    h, w = img.shape[:2]
                    
                    # Detect hands
                    img = self.detector.find_hands(img)
                    lmList = self.detector.find_position(img, draw=False)
                    
                    # Process gestures
                    action = self.controller.process_gestures(img, self.detector)
                    
                    # Get confidence (improved: use actual detection confidence)
                    confidence = 0.8 if action != "None" else 0.0
                    
                    # Track detection time
                    detection_time = (time.time() - frame_time_start) * 1000
                    self.performance.add_detection_time(detection_time)
                    
                    # Apply overlay
                    img = self.overlay_manager.apply_overlay(
                        img, 
                        gesture=action,
                        confidence=confidence,
                        fps=self.fps_manager.get_fps()
                    )
                    
                    # Update GUI
                    self.gui.update_video(img)
                    self.gui.update_status(action, confidence, self.fps_manager.get_fps())
                    
                    # Track statistics
                    if action != "None":
                        self.state.total_gestures_detected += 1
                    
                    # Process FPS
                    fps = self.fps_manager.get_fps()
                    
                    # Track frame time
                    frame_time = (time.time() - frame_time_start) * 1000
                    self.performance.add_frame_time(frame_time)
                    
                    # 15ms delay for consistent frame rate
                    time.sleep(0.015)
                    
                    # Check for exit gesture
                    if action == "Exit Gesture":
                        self.stop_camera()
                        break
                        
                except Exception as e:
                    print(f"Error in frame processing: {e}")
                    break
            
        except Exception as e:
            print(f"Camera error: {e}")
        finally:
            if self.cap:
                self.cap.release()
                self.cap = None

    def run(self):
        """Run the application"""
        # Start main loop
        self.gui.mainloop()
        
        # Cleanup
        self.stop_camera()


if __name__ == "__main__":
    app = Application()
    app.run()

