import pyautogui
import screen_brightness_control as sbc
import numpy as np
import time
from utils import map_range

# Optional audio control - will fall back gracefully if unavailable
try:
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    AUDIO_AVAILABLE = True
except:
    AUDIO_AVAILABLE = False


class GestureController:
    def __init__(self):
        pyautogui.FAILSAFE = True
        self.wScr, self.hScr = pyautogui.size()

        # Audio setup
        self.volume = None
        self.volRange = None
        self.minVol = 0
        self.maxVol = 100
        
        if AUDIO_AVAILABLE:
            try:
                devices = AudioUtilities.GetSpeakers()
                if devices:
                    try:
                        interface = devices.Activate(
                            IAudioEndpointVolume._iid_,
                            CLSCTX_ALL,
                            None
                        )
                        self.volume = cast(interface, POINTER(IAudioEndpointVolume))
                        self.volRange = self.volume.GetVolumeRange()
                        self.minVol = self.volRange[0]
                        self.maxVol = self.volRange[1]
                    except Exception as audio_err:
                        print("[!] Audio control not available (non-critical):", str(audio_err)[:50])
                        self.volume = None
            except Exception as e:
                print("[!] Audio setup skipped (non-critical):", str(e)[:50])
                self.volume = None

        # Smoothing for mouse movement
        self.smoothening = 5
        self.plocX, self.plocY = 0, 0
        self.clocX, self.clocY = 0, 0

        # Cooldowns
        self.last_action_time = 0
        self.action_cooldown = 1.0  # seconds

    def process_gestures(self, img, detector):
        lmList = detector.lmList

        if len(lmList) == 0:
            return "None"

        fingers = detector.fingers_up()
        action_text = "None"

        # Area for mouse movement
        frameR = 100
        h, w, c = img.shape

        # Move Cursor: Index finger up
        if fingers == [0, 1, 0, 0, 0] or fingers == [1, 1, 0, 0, 0]:

            x1, y1 = lmList[8][1:]

            # Convert coordinates
            x3 = np.interp(x1, [frameR, w - frameR], [0, self.wScr])
            y3 = np.interp(y1, [frameR, h - frameR], [0, self.hScr])

            # Smooth movement
            self.clocX = self.plocX + (x3 - self.plocX) / self.smoothening
            self.clocY = self.plocY + (y3 - self.plocY) / self.smoothening

            try:
                pyautogui.moveTo(
                    self.wScr - self.clocX,
                    self.clocY
                )
            except pyautogui.FailSafeException:
                pass

            self.plocX, self.plocY = self.clocX, self.clocY

            action_text = "Moving Cursor"

        # Left Click / Next Slide
        if fingers == [0, 1, 1, 0, 0]:

            length, img, lineInfo = detector.find_distance(8, 12, img)

            if length < 40:
                action_text = "Left Click"

                if time.time() - self.last_action_time > 0.5:
                    pyautogui.click()
                    self.last_action_time = time.time()

            else:
                action_text = "Next Slide"

                if time.time() - self.last_action_time > self.action_cooldown:
                    pyautogui.press('right')
                    self.last_action_time = time.time()

        # Right Click
        if fingers == [0, 1, 1, 1, 0]:

            action_text = "Right Click"

            if time.time() - self.last_action_time > 0.5:
                pyautogui.rightClick()
                self.last_action_time = time.time()

        # Drag Mode
        if fingers == [0, 0, 0, 0, 0]:

            action_text = "Drag Mode"

        # Volume Control
        if fingers == [1, 1, 0, 0, 0]:

            length, img, lineInfo = detector.find_distance(4, 8, img)

            if self.volume:
                vol = map_range(
                    length,
                    20,
                    200,
                    self.minVol,
                    self.maxVol
                )

                try:
                    self.volume.SetMasterVolumeLevel(vol, None)
                except Exception:
                    pass

            action_text = f"Volume: {int(length)}"

        # Brightness Control
        if fingers == [1, 0, 1, 0, 0]:

            length, img, lineInfo = detector.find_distance(4, 12, img)

            brightness = map_range(length, 20, 200, 0, 100)

            try:
                sbc.set_brightness(int(brightness))
            except Exception:
                pass

            action_text = f"Brightness: {int(brightness)}"

        # Media Control / Screenshot
        if fingers == [1, 1, 1, 1, 1] or fingers == [0, 1, 1, 1, 1]:

            # Open Palm
            if fingers == [1, 1, 1, 1, 1]:

                action_text = "Media Pause/Play"

                if time.time() - self.last_action_time > self.action_cooldown:
                    pyautogui.press('playpause')
                    self.last_action_time = time.time()

            # Screenshot Gesture
            elif fingers == [0, 1, 1, 1, 1]:

                action_text = "Screenshot"

                if time.time() - self.last_action_time > self.action_cooldown:

                    pyautogui.screenshot(
                        f"screenshot_{int(time.time())}.png"
                    )

                    self.last_action_time = time.time()

        # Exit Gesture
        if fingers == [1, 0, 0, 0, 1]:

            action_text = "Exit Gesture"

        return action_text