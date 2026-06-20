from logic.relay_api import *

class TimerPanel():
    def __init__(self, relay_board_networking_instance):
        self.timer_enabled = False
        self.remaining_time = 0
        self.relay_board_networking = relay_board_networking_instance


    # enables the timer if not enabled and sets the countdown to 1200 seconds (20 minutes)
    def enable_timer(self):
       self.timer_enabled = True
       self.remaining_time = 1200
       self.relay_board_networking.set_relay("on")

    def update_timer(self):
        if (self.timer_enabled and self.remaining_time > 0):
            self.remaining_time = self.remaining_time - 1
            return
        if (self.timer_enabled and self.remaining_time <= 0):
            self.timer_enabled = False
            self.relay_board_networking.set_relay("off")
        return

    def disable_timer(self):
        self.timer_enabled = False

    def get_timer_status(self):
        return self.timer_enabled

    def get_remaining_time(self):
        if (self.timer_enabled):
            return self.remaining_time
        else:
            return 0
