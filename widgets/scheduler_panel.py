from logic.scheduler_logic import Scheduler_Logic
from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty, ListProperty

class SchedulerPanel(Screen):

    scheduler_logic_instance = ObjectProperty(None)
    days_list = ListProperty([False] * 7)
    time_list = [False] * 672
    time_shown_list = ListProperty([False] * 96)
    def __init__ (self, scheduler_logic_instance1, **kwargs):


        super().__init__(**kwargs)
        self.scheduler_logic_instance = scheduler_logic_instance1
        self.days_list[0] = True


    def save_schedule(self):
        self.scheduler_logic_instance.load_schedule(True)
        count = 0
        for i in range(0,7):
            match i:
                case 0:
                    key1 = "Monday"
                case 1:
                    key1 = "Tuesday"
                case 2:
                    key1 = "Wednesday"
                case 3:
                    key1 = "Thursday"
                case 4:
                    key1 = "Friday"
                case 5:
                    key1 = "Saturday"
                case 6:
                    key1 = "Sunday"

            for j in range(0,24):
                    for k in range(0,60,15):
                        if self.time_list[count]:
                            self.scheduler_logic_instance.set_value(key1, f"{j:02}:{k:02}", True)
                        count = count + 1
        self.scheduler_logic_instance.save_schedule()


    def change_day(self, day):
        if self.days_list[day]:
            return
        for i in range(0,7):
            self.days_list[i] = False
        self.days_list[day] = True

        for j in range(0,96):
          self.time_shown_list[j] = self.time_list[j + (day * 96)]

        #code here to swap the timelist

    def load_schedule(self):
        self.scheduler_logic_instance.load_schedule()
        schedule_dict = self.scheduler_logic_instance.get_all_values()
        count = 0
        for i in range(0,7):
            match i:
                case 0:
                    key1 = "Monday"
                case 1:
                    key1 = "Tuesday"
                case 2:
                    key1 = "Wednesday"
                case 3:
                    key1 = "Thursday"
                case 4:
                    key1 = "Friday"
                case 5:
                    key1 = "Saturday"
                case 6:
                    key1 = "Sunday"

            for j in range(0,24):
                    for k in range(0,60,15):
                        self.time_list[count] = schedule_dict[key1][f"{j:02}:{k:02}"]
                        count = count + 1
        for l in range(0,7):
            if self.days_list[l]:
                day = l
        for m in range(0,96):
          self.time_shown_list[m] = self.time_list[m + (day * 96)]


    def back_to_main(self):
        from kivy.app import App
        App.get_running_app().sm.current = 'main screen'

    def on_button_press(self, button_number):
        for l in range(0,7):
            if self.days_list[l]:
                day = l
        if self.time_shown_list[button_number]:
            self.time_shown_list[button_number] = False
            self.time_list[button_number + (day * 96)] = False
        else:
            self.time_shown_list[button_number] = True
            self.time_list[button_number + (day * 96)] = True





