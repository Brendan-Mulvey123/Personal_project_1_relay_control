from logic.timer_logic import *
import os
import re
from datetime import datetime

class Scheduler_Logic():
    def __init__ (self, current_timer):
        self.timer1 = current_timer
        self.schedule = {}
        #self.schedule["monday"] = {}
        #self.schedule["monday"]["00:00"] = False
        #self.schedule["monday"]["00:15"] = False
        #print(f"Dict is {self.schedule}")
        self.load_schedule()

    def load_schedule(self, reset=False):
        self.schedule.clear()
        self.error = 0
        file1 = os.path.join("data", "weekly_schedule.json")
        if not reset:


            if os.path.isfile(file1):
                self.schedule["Monday"] = {}
                self.schedule["Tuesday"] = {}
                self.schedule["Wednesday"] = {}
                self.schedule["Thursday"] = {}
                self.schedule["Friday"] = {}
                self.schedule["Saturday"] = {}
                self.schedule["Sunday"] = {}
                with open(file1) as f:
                    for i, line in enumerate(f):
                        key1 = None
                        if (i >= 2 and i < 98):
                            key1 = "Monday"
                        elif (i > 99 and i < 196):
                            key1 = "Tuesday"
                        elif (i > 197 and i < 294):
                            key1 = "Wednesday"
                        elif (i > 295 and i < 392):
                            key1 = "Thursday"
                        elif (i > 393 and i < 490):
                            key1 = "Friday"
                        elif (i > 491 and i < 588):
                            key1 = "Saturday"
                        elif (i > 589 and i < 686):
                            key1 = "Sunday"
                        if key1 != None:
                            key2 = re.findall(r'^\s{4}"((?:2[0-3]|[01][0-9]):(?:00|15|30|45))"', line)
                            if "False" in line:
                                self.schedule[key1][key2[0]] = False
                            elif "True" in line:
                                self.schedule[key1][key2[0]] = True
                            else:
                                self.error = 1

        if ((not os.path.isfile(file1)) or self.error == 1 or reset):
            # Initialize all values to False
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
                self.schedule[key1] = {}

                for j in range(0,24):
                    for k in range(0,60,15):
                        self.schedule[key1][f"{j:02}:{k:02}"] = False


    def save_schedule(self):
        file1 = os.path.join("data", "weekly_schedule.json")
        if os.path.exists(file1):
            os.remove(file1)
        with open(file1, 'w') as f:
            f.write(f"{{\n")
            for key1 in self.schedule:
                f.write(f"  \"{key1}\": {{\n")
                for key2 in self.schedule[key1]:
                    f.write(f"    \"{key2}\": \"{self.schedule[key1][key2]}\",\n")
                f.write(f"  }},\n")
            f.write(f"}}")


    def set_value(self, key1, key2, value):
        self.schedule[key1][key2] = value

    def get_value(self, key1, key2):
        return self.schedule[key1][key2]

    def get_all_values(self):
        return self.schedule

    def update_scheduler(self):
        current_time = datetime.now()
        min1 = current_time.strftime("%M")
        if (min1 == "00" or min1 == "15" or min1 == "30" or min1 == "45"):
            hour1 = current_time.strftime("%H")
            day = current_time.strftime("%A")
            if self.schedule[day][f"{hour1}:{min1}"] == True:
                self.timer1.enable_timer()




