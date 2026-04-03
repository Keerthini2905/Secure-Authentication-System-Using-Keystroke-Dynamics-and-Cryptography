import time
import threading
from pynput import keyboard


class KeystrokeRecorder:
    """Record key press and release times using pynput.

    The listener runs in a background thread. Recording only occurs when
    `start()` has been called (e.g., when the textbox gains focus) and stops
    on `stop()` (e.g., on Enter or when a button is clicked).
    """

    def __init__(self):
        self.lock = threading.Lock()
        self.press_times = {}  # map key_str -> press_time
        self.records = []  # list of (key_str, press_time, release_time)
        self.listener = None
        self.active = False

    def _key_to_str(self, key):
        try:
            return key.char
        except AttributeError:
            return str(key)

    def _on_press(self, key):
        if not self.active:
            return
        t = time.time()
        k = self._key_to_str(key)
        with self.lock:
            # store the most recent press time for this key
            self.press_times[k] = t

    def _on_release(self, key):
        if not self.active:
            return
        t = time.time()
        k = self._key_to_str(key)
        with self.lock:
            press_t = self.press_times.pop(k, None)
            if press_t is not None:
                self.records.append((k, press_t, t))
        # if user pressed Enter, stop recording (typing complete)
        if key == keyboard.Key.enter:
            # stop listener asynchronously
            self.stop()

    def start(self):
        """Start the pynput listener and begin recording."""
        if self.listener is not None:
            self.active = True
            return
        self.active = True
        self.listener = keyboard.Listener(on_press=self._on_press, on_release=self._on_release)
        self.listener.start()

    def stop(self):
        """Stop recording and terminate the listener."""
        self.active = False
        if self.listener is not None:
            try:
                self.listener.stop()
            except Exception:
                pass
            self.listener = None

    def reset(self):
        with self.lock:
            self.press_times.clear()
            self.records.clear()

    def get_feature_vector(self):
        """Return a feature vector: interleaved hold times and flight times."""
        with self.lock:
            recs = list(self.records)
        if not recs:
            return []
        # compute holds
        holds = [r[2] - r[1] for r in recs]
        # compute flights (time between previous release and next press)
        flights = []
        for i in range(1, len(recs)):
            flights.append(recs[i][1] - recs[i - 1][2])
        vec = []
        for i, h in enumerate(holds):
            vec.append(h)
            if i < len(flights):
                vec.append(flights[i])
        return vec

