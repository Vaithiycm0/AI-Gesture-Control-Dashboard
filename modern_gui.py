import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageTk
import cv2
import time
from datetime import datetime


class ModernDashboard(ctk.CTk):

    def __init__(self, on_start_stop=None):
        super().__init__()

        self.on_start_stop = on_start_stop

        # Window
        self.title("AI Gesture Control Dashboard v2.0")
        self.geometry("1600x900")
        self.minsize(1400, 800)

        # Theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Colors
        self.bg_primary = "#0F172A"
        self.bg_secondary = "#1E293B"
        self.card_color = "#111827"
        self.accent = "#38BDF8"
        self.purple = "#8B5CF6"
        self.green = "#22C55E"
        self.orange = "#F59E0B"
        self.red = "#EF4444"
        self.text = "#F8FAFC"

        self.configure(fg_color=self.bg_primary)

        # Variables
        self.camera_running = False
        self.current_image = None
        self.gesture_text = ctk.StringVar(value="None")
        self.fps_text = ctk.StringVar(value="0 FPS")
        self.status_text = ctk.StringVar(value="AI ACTIVE")
        self.confidence_text = ctk.StringVar(value="92%")
        self.camera_status = ctk.StringVar(value="DISCONNECTED")

        self._create_ui()

    # =========================================================
    # UI CREATION
    # =========================================================

    def _create_ui(self):

        # Main layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._create_sidebar()
        self._create_header()
        self._create_main_content()

    # =========================================================
    # SIDEBAR
    # =========================================================

    def _create_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=220,
            fg_color="#F3F4F6",
            corner_radius=0
        )

        sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        sidebar.grid_rowconfigure(3, weight=1)

        title = ctk.CTkLabel(
            sidebar,
            text="Dashboard",
            font=("Segoe UI", 22, "bold"),
            text_color="#111827"
        )

        title.pack(pady=(30, 15), padx=20, anchor="w")

        self.start_button = ctk.CTkButton(
            sidebar,
            text="Start Camera",
            command=self._toggle_camera,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="#FFFFFF",
            corner_radius=12,
            height=45
        )

        self.start_button.pack(fill="x", padx=20, pady=(10, 10))

        self.exit_button = ctk.CTkButton(
            sidebar,
            text="Exit",
            command=self.destroy,
            fg_color="#E5E7EB",
            hover_color="#D1D5DB",
            text_color="#111827",
            corner_radius=12,
            height=45
        )

        self.exit_button.pack(fill="x", padx=20, pady=(0, 20))

        divider = ctk.CTkLabel(
            sidebar,
            text="",
            fg_color="#D1D5DB",
            height=1
        )

        divider.pack(fill="x", padx=20, pady=(0, 20))

        info_label = ctk.CTkLabel(
            sidebar,
            text="Simple and professional interface for gesture control.\nClick Start Camera to begin.",
            font=("Segoe UI", 12),
            text_color="#4B5563",
            wraplength=180,
            justify="left"
        )

        info_label.pack(padx=20)

        footer = ctk.CTkLabel(
            sidebar,
            text="Version 2.0",
            font=("Segoe UI", 11),
            text_color="#6B7280"
        )

        footer.pack(side="bottom", pady=20)

    # =========================================================
    # HEADER
    # =========================================================

    def _create_header(self):

        header = ctk.CTkFrame(
            self,
            height=80,
            fg_color="transparent"
        )

        header.grid(row=0, column=1, sticky="ew", padx=(20, 20), pady=(20, 0))
        header.grid_columnconfigure(0, weight=1)
        header.grid_columnconfigure(1, weight=0)

        title = ctk.CTkLabel(
            header,
            text="Gesture Control Dashboard",
            font=("Segoe UI", 28, "bold"),
            text_color="#111827"
        )

        title.grid(row=0, column=0, sticky="w")

        right_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        right_frame.grid(row=0, column=1, sticky="e")

        time_label = ctk.CTkLabel(
            right_frame,
            text=datetime.now().strftime("%H:%M:%S"),
            font=("Segoe UI", 14),
            text_color="#6B7280"
        )

        time_label.pack(side="left", padx=(0, 20))

        status_label = ctk.CTkLabel(
            right_frame,
            text="System Ready",
            font=("Segoe UI", 14, "bold"),
            text_color="#10B981"
        )

        status_label.pack(side="left")

    # =========================================================
    # MAIN CONTENT
    # =========================================================

    def _create_main_content(self):

        main = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        main.grid(row=1, column=1, sticky="nsew", padx=(20, 20), pady=(20, 20))

        main.grid_columnconfigure(0, weight=3)
        main.grid_columnconfigure(1, weight=1)
        main.grid_rowconfigure(0, weight=1)

        self._create_webcam(main)
        self._create_status_panel(main)

    # =========================================================
    # WEBCAM
    # =========================================================

    def _create_webcam(self, parent):

        webcam_frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=24
        )

        webcam_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 20)
        )

        webcam_frame.grid_rowconfigure(1, weight=1)
        webcam_frame.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            webcam_frame,
            text="Live Camera Feed",
            font=("Segoe UI", 18, "bold"),
            text_color="#111827"
        )

        title.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 10))

        self.video_canvas = tk.Canvas(
            webcam_frame,
            bg="#000000",
            bd=0,
            highlightthickness=0
        )

        self.video_canvas.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))

        self.video_status = ctk.CTkLabel(
            webcam_frame,
            text="Camera Offline",
            font=("Segoe UI", 14),
            text_color="#6B7280"
        )

        self.video_status.grid(row=2, column=0, sticky="w", padx=20, pady=(0, 20))

    # =========================================================
    # STATUS PANEL
    # =========================================================

    def _create_status_panel(self, parent):

        panel = ctk.CTkFrame(
            parent,
            fg_color="#F8FAFC",
            corner_radius=24
        )

        panel.grid(row=0, column=1, sticky="nsew")
        panel.grid_rowconfigure(4, weight=1)

        status_title = ctk.CTkLabel(
            panel,
            text="Status Overview",
            font=("Segoe UI", 20, "bold"),
            text_color="#111827"
        )

        status_title.pack(anchor="w", padx=20, pady=(20, 20))

        metric_items = [
            ("Current Gesture", self.gesture_text),
            ("FPS", self.fps_text),
            ("Confidence", self.confidence_text),
            ("Camera Status", self.camera_status)
        ]

        for label_text, variable in metric_items:
            card = ctk.CTkFrame(
                panel,
                fg_color="#FFFFFF",
                corner_radius=18
            )
            card.pack(fill="x", padx=20, pady=10)

            label = ctk.CTkLabel(
                card,
                text=label_text,
                font=("Segoe UI", 12),
                text_color="#6B7280"
            )
            label.pack(anchor="w", padx=18, pady=(18, 4))

            value = ctk.CTkLabel(
                card,
                textvariable=variable,
                font=("Segoe UI", 20, "bold"),
                text_color="#111827"
            )
            value.pack(anchor="w", padx=18, pady=(0, 18))

        spacer = ctk.CTkLabel(panel, text="", fg_color="transparent")
        spacer.pack(expand=True)

        note = ctk.CTkLabel(
            panel,
            text="Use the control panel to start the camera and monitor detection in real time.",
            font=("Segoe UI", 11),
            text_color="#6B7280",
            wraplength=260,
            justify="left"
        )
        note.pack(fill="x", padx=20, pady=(0, 20))

    # =========================================================
    # UPDATE VIDEO
    # =========================================================

    def update_video(self, frame):

        if frame is None:
            return

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)

        canvas_width = self.video_canvas.winfo_width()
        canvas_height = self.video_canvas.winfo_height()
        if canvas_width < 10 or canvas_height < 10:
            canvas_width = 900
            canvas_height = 550

        img = img.resize((canvas_width, canvas_height))

        self.current_image = ImageTk.PhotoImage(img)

        self.video_canvas.delete("all")
        self.video_canvas.create_image(
            0,
            0,
            anchor="nw",
            image=self.current_image
        )

    # =========================================================
    # UPDATE STATUS
    # =========================================================

    def update_status(self, gesture="None", confidence=0.0, fps=0):

        self.gesture_text.set(gesture)
        
        # Format confidence
        if isinstance(confidence, (int, float)):
            conf_val = f"{int(confidence * 100)}%"
        else:
            conf_val = str(confidence)
        self.confidence_text.set(conf_val)
        
        # Format FPS
        self.fps_text.set(f"{fps} FPS")

    # =========================================================
    # CAMERA CONTROL METHODS
    # =========================================================

    def _toggle_camera(self):
        self.camera_running = not self.camera_running

        if self.camera_running:
            self.start_button.configure(
                text="🔴 Stop Camera",
                fg_color=self.red,
                hover_color="#8E3531"
            )
            if self.on_start_stop:
                self.on_start_stop(True)
        else:
            self.start_button.configure(
                text="📹 Start Camera",
                fg_color=self.card_color,
                hover_color=self.accent
            )
            if self.on_start_stop:
                self.on_start_stop(False)

    def _on_start_camera(self):
        """Handle camera start"""
        self.camera_running = True
        self.camera_status.set("CONNECTED")
        self.video_status.configure(text="Camera Running... Show hand gestures!")
        if hasattr(self, "start_button"):
            self.start_button.configure(
                text="🔴 Stop Camera",
                fg_color=self.red,
                hover_color="#8E3531"
            )

    def _on_stop_camera(self):
        """Handle camera stop"""
        self.camera_running = False
        self.camera_status.set("DISCONNECTED")
        self.video_status.configure(text="Camera Stopped")
        self.video_canvas.delete("all")
        if hasattr(self, "start_button"):
            self.start_button.configure(
                text="📹 Start Camera",
                fg_color=self.card_color,
                hover_color=self.accent
            )

    # =========================================================
    # RUN
    # =========================================================

    def run(self):
        self.mainloop()


# =============================================================
# MAIN
# =============================================================

if __name__ == "__main__":

    app = ModernDashboard()
    app.run()