import time
import numpy as np

class FPSManager:
    def __init__(self):
        self.pTime = 0

    def get_fps(self):
        cTime = time.time()
        fps = 1 / (cTime - self.pTime) if (cTime - self.pTime) > 0 else 0
        self.pTime = cTime
        return int(fps)

def map_range(value, in_min, in_max, out_min, out_max):
    """
    Maps a value from one range to another.
    Similar to Arduino's map() function.
    """
    # Constrain the value to the input range to avoid out of bounds mapping
    value = max(min(value, in_max), in_min)
    return np.interp(value, [in_min, in_max], [out_min, out_max])
