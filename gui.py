import customtkinter as ctk
from PIL import Image, ImageTk
import cv2


class GestureGUI(ctk.CTk):
    def __init__(self, on_start_stop, on_conf_change):
        super().__init__()

        self.title("AI Gesture Control System")
        self.geometry("1000x650")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.on_start_stop = on_start_stop
        self.on_conf_change = on_conf_change

        self.camera_running = False

        self.setup_ui()

    def setup_ui(self):

        # Configure Grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(
            self,
            width=250,
            corner_radius=0
        )

        self.sidebar_frame.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar_frame.grid_rowconfigure(5, weight=1)

        # Logo
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Gesture Control",
            font=ctk.CTkFont(size=24, weight="bold")
        )

        self.logo_label.grid(
            row=0,
            column=0,
            padx=20,
            pady=(20, 10)
        )

        # Start Button
        self.start_btn = ctk.CTkButton(
            self.sidebar_frame,
            text="Start Camera",
            command=self.toggle_camera
        )

        self.start_btn.grid(
            row=1,
            column=0,
            padx=20,
            pady=10
        )

        # Confidence Label
        self.conf_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Detection Confidence:"
        )

        self.conf_label.grid(
            row=2,
            column=0,
            padx=20,
            pady=(20, 0),
            sticky="w"
        )

        # Confidence Slider
        self.conf_slider = ctk.CTkSlider(
            self.sidebar_frame,
            from_=0.1,
            to=1.0,
            command=self.on_conf_change
        )

        self.conf_slider.set(0.7)

        self.conf_slider.grid(
            row=3,
            column=0,
            padx=20,
            pady=10
        )

        # Exit Button
        self.exit_btn = ctk.CTkButton(
            self.sidebar_frame,
            text="Exit Application",
            fg_color="transparent",
            border_width=2,
            text_color=("gray10", "#DCE4EE"),
            command=self.destroy
        )

        self.exit_btn.grid(
            row=6,
            column=0,
            padx=20,
            pady=20,
            sticky="s"
        )

        # Main Frame
        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main_frame.grid(
            row=0,
            column=1,
            padx=20,
            pady=20,
            sticky="nsew"
        )

        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Status Variables
        self.action_var = ctk.StringVar(value="Action: None")
        self.fps_var = ctk.StringVar(value="FPS: 0")

        # Action Label
        self.action_lbl = ctk.CTkLabel(
            self.main_frame,
            textvariable=self.action_var,
            font=ctk.CTkFont(size=18, weight="bold")
        )

        self.action_lbl.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        # FPS Label
        self.fps_lbl = ctk.CTkLabel(
            self.main_frame,
            textvariable=self.fps_var,
            font=ctk.CTkFont(size=16)
        )

        self.fps_lbl.grid(
            row=0,
            column=2,
            padx=10,
            pady=10,
            sticky="e"
        )

        # Video Label
        self.video_label = ctk.CTkLabel(
            self.main_frame,
            text="Camera Offline",
            width=700,
            height=500,
            fg_color="gray20",
            corner_radius=10
        )

        self.video_label.grid(
            row=1,
            column=0,
            columnspan=3,
            padx=10,
            pady=10
        )

    def toggle_camera(self):

        self.camera_running = not self.camera_running

        if self.camera_running:

            self.start_btn.configure(
                text="Stop Camera",
                fg_color="#C8504B",
                hover_color="#8E3531"
            )

        else:

            self.start_btn.configure(
                text="Start Camera",
                fg_color=["#3a7ebf", "#1f538d"],
                hover_color=["#325882", "#14375e"]
            )

            self.video_label.configure(
                image=None,
                text="Camera Offline"
            )

        self.on_start_stop(self.camera_running)

    def update_video(self, frame):

        if frame is not None:

            # Convert BGR to RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Convert to PIL image
            img = Image.fromarray(frame)

            # Resize image
            img = img.resize((700, 500))

            # Convert to CTkImage
            ctk_img = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=(700, 500)
            )

            # Store reference
            self.current_image = ctk_img

            # Update label
            self.video_label.configure(
                image=self.current_image,
                text=""
            )

    def update_status(self, action, fps):

        self.action_var.set(f"Action: {action}")
        self.fps_var.set(f"FPS: {fps}")