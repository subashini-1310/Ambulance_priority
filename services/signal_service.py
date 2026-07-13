import time
from config import GREEN_DURATION

class SignalService:
    def __init__(self):
        self.current_green = 0
        self.green_start_time = time.time()
        self.ambulance_active = False
        self.saved_road = 0
        self.saved_remaining = GREEN_DURATION

    def update(self):
        elapsed = time.time() - self.green_start_time
        remaining = int(GREEN_DURATION - elapsed)

        if not self.ambulance_active:
            if elapsed >= GREEN_DURATION:
                self.current_green = (self.current_green + 1) % 4
                self.green_start_time = time.time()

        return max(0, remaining)

    def activate_emergency(self):
        if not self.ambulance_active:
            self.ambulance_active = True
            self.saved_road = self.current_green
            self.saved_remaining = self.update()

            # Road 1 becomes green
            self.current_green = 0

    def deactivate_emergency(self):
        if self.ambulance_active:
            self.ambulance_active = False
            self.current_green = self.saved_road
            self.green_start_time = time.time() - (GREEN_DURATION - self.saved_remaining)