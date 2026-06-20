import ipaddress

from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition, NoTransition
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.properties import StringProperty, ColorProperty

# Import UI panels
from widgets.connection_panel import ConnectionPanel
from widgets.scheduler_panel import SchedulerPanel

# Import logic modules
from logic.settings_manager import load_settings, save_settings
from logic.auth_manager import load_password
from logic.relay_api import Relay_board_networking
from logic.timer_logic import TimerPanel
from logic.scheduler_logic import Scheduler_Logic



class MainScreen(Screen):

    Relay_status = StringProperty("")
    Timer_status = StringProperty("")
    Scheduler_enabled = StringProperty("Disabled")
    status_color = ColorProperty((0.9, 0.9, 0.9, 1))

    def update_status_label(self, new_relay_status, new_color):
        self.Relay_status = new_relay_status
        self.status_color = new_color

    def Turn_on_or_off_relay(self, timer_on):
        from kivy.app import App
        app_instance = App.get_running_app()
        if not app_instance.board_connection.is_board_connected():
            return
        if app_instance.board_connection.Get_update_from_relay_board() == 10:
            app_instance.board_connection.set_relay("on")
        elif app_instance.board_connection.Get_update_from_relay_board() == 11 and not timer_on:
            app_instance.board_connection.set_relay("off")
            app_instance.relay_timer.disable_timer()
        if timer_on:
            app_instance.relay_timer.enable_timer()

    def Enable_disable_scheduler(self):
        from kivy.app import App
        app_instance = App.get_running_app()
        if not app_instance.board_connection.is_board_connected():
            self.Scheduler_enabled = "Disabled"
            return
        if self.Scheduler_enabled == "Disabled":
            self.Scheduler_enabled = "Enabled"
        elif self.Scheduler_enabled == "Enabled":
            self.Scheduler_enabled = "Disabled"


    def update_timer_status(self, timer_status):
        self.Timer_status = timer_status

    def switch_to_connection_panel(self):
        from kivy.app import App
        app_instance = App.get_running_app()
        app_instance.sm.current = 'Connect to board'

    def get_scheduler_ststus(self):
        return self.Scheduler_enabled

    def switch_to_scheduler_panel(self):
        from kivy.app import App
        app_instance = App.get_running_app()
        app_instance.sm.current = 'Scheduler Panel'


class RelayControllerApp(App):
    def build(self):
        # Load all KV files
        Builder.load_file("ui/main.kv")
        Builder.load_file("ui/connection_panel.kv")
        Builder.load_file("ui/scheduler_panel.kv")

        # Load saved settings (IP, credentials, scheduler state)
        self.board_connection = Relay_board_networking()
        self.board_connection.set_ip_address(load_settings("ip_address"))
        self.board_connection.set_board_port(load_settings("port_number"))
        self.board_connection.set_board_password(load_password())

        # Create the timer
        self.relay_timer = TimerPanel(self.board_connection)

        # Create the scheduler
        self.scheduler_instance = Scheduler_Logic(self.relay_timer)
        self.scheduler_instance.load_schedule(True)

        # Create the screen manager
        self.sm = ScreenManager(transition=NoTransition())

        # Create root UI

        self.sm.add_widget(MainScreen(name='main screen'))
        self.panel1 = ConnectionPanel(board_connection_instance=self.board_connection, name='Connect to board')

        self.sm.add_widget(self.panel1)
        self.panel2 = SchedulerPanel(scheduler_logic_instance1=self.scheduler_instance, name='Scheduler Panel')
        self.sm.add_widget(self.panel2)

        self.sm.current = 'Connect to board'

        # Start periodic updates
        Clock.schedule_interval(self.update_relay_status, 1)      # every second
        Clock.schedule_interval(self.update_schedule, 60)               # every minute

        return self.sm

    def update_relay_status(self, dt):
        """
        Poll the ETH002 board and update the UI.
        """
        main_screen_instance = self.sm.get_screen('main screen')
        if self.board_connection.is_board_connected:
            self.status = self.board_connection.Get_update_from_relay_board()
            if self.status == 10:
                main_screen_instance.update_status_label("Relay OFF", (1, 0, 0, 1))
            elif self.status == 11:
                main_screen_instance.update_status_label("Relay ON", (0, 1, 0, 1))
            else:
                main_screen_instance.update_status_label("Board Disconnected", (0.9, 0.9, 0.9, 1))
        else:
            main_screen_instance.update_status_label("Board Disconnected", (0.9, 0.9, 0.9, 1))
        self.relay_timer.update_timer()
        if self.relay_timer.get_timer_status():
            remaining_time = f"{self.relay_timer.get_remaining_time() // 60:02}:{self.relay_timer.get_remaining_time() % 60:02}"
            main_screen_instance.update_timer_status("Time_remaining " + remaining_time)
        else:
            main_screen_instance.update_timer_status("Timer off")

    def update_schedule(self, dt):
        main_screen_instance = self.sm.get_screen('main screen')
        if main_screen_instance.get_scheduler_ststus() == "Enabled":
            self.scheduler_instance.update_scheduler()

    def on_start(self):
        # 2. Bind the close request to your cleanup function
        Window.bind(on_request_close=self.on_request_close)

    def on_request_close(self, *args):
        # 3. Run your cleanup code here while everything still exists
        print("App closing! Running cleanup...")
        if self.board_connection.is_board_connected() == True:
            self.board_connection.close_connection()
            self.board_connection = None
            print("disconnected serial connection")


    def on_stop(self):
        """
        Save settings when app closes.
        """
        #save_settings(self.settings)
        pass



if __name__ == "__main__":
    Window.minimum_width = 800
    Window.minimum_height = 600
    RelayControllerApp().run()
