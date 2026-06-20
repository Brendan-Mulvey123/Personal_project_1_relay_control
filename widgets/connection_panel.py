from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from logic.settings_manager import save_settings
from logic.auth_manager import save_username_password
import re

class ConnectionPanel(Screen):
    board_connection = ObjectProperty(None)
    connection_status = StringProperty("Disconnected")
    button_feedback = StringProperty("")
    def __init__ (self, board_connection_instance, **kwargs):

        super().__init__(**kwargs)
        self.board_connection = board_connection_instance


    def on_try_connection(self):
        """
        Called when 'Test Connection' button is pressed.
        Actual connection logic lives in logic/relay_api.py.
        """
        if self.check_inputs():
            result = self.board_connection.Connect_to_relay_board()
            if result == 0:
                self.connection_status = "Connected"
            elif result == 1:
                self.connection_status = "Disconnected: A password is required"
            elif result == 2:
                self.connection_status = "Disconnected: Incorrect password"
            elif result == 3:
                self.connection_status = "Disconnected: Connection failed, check IP/Port number"
            elif result == 4:
                self.connection_status = "Disconnected: Unknown Error"
        #Set status label based on return value


    def check_inputs(self):
        if not self.validate_ip(self.ids.ip_input.text):
            if not self.board_connection.is_board_connected():
                self.connection_status = "Disconnected:  Invalid IP address"
                return False
            else:
                self.connection_status = "Connected:  Invalid IP address"
                return False
        self.board_connection.set_ip_address(self.ids.ip_input.text)

        if not self.validate_port(self.ids.ip_input2.text):
            if not self.board_connection.is_board_connected():
                self.connection_status = "Disconnected:  Invalid Port Number"
                return False
            else:
                self.connection_status = "Connected:  Invalid Port Number"
                return False
        self.board_connection.set_board_port(self.ids.ip_input2.text)

        if self.ids.ip_input3.text == "":
            self.board_connection.set_board_password(None)
        else:
            self.board_connection.set_board_password(self.ids.ip_input3.text)

        return True


    def on_save_settings(self):
        """
        Called when 'Save Settings' button is pressed.
        """
        if self.check_inputs():
            save_settings(self.board_connection.get_ip_address(), self.board_connection.get_board_port())
            if self.board_connection.get_board_password() == None:
                save_username_password("")
                self.button_feedback = "Saved updated IP and Port number"
            else:
                save_username_password(self.board_connection.get_board_password())
                self.button_feedback = "Saved updated IP/Port number and password"
        else:
            self.button_feedback = "Failed to update connection settings"



    def update_status(self):
        #Called when one of the text inputs changed.  Updates the status message
        self.button_feedback = ""


    def validate_ip(self, text):
        # Simple IPv4 regex
        pattern = r"^(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\." \
                  r"(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\." \
                  r"(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\." \
                  r"(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$"

        if re.match(pattern, text):
            print("Valid IPv4 address:", text)
            return True
        else:
            print("Invalid IPv4:", text)
            return False

    def validate_port(self, text):
        pattern = r'\d{1,5}'
        if re.match(pattern, text):
            print("Valid port number:", text)
            return True
        else:
            print("Invalid port number:", text)
            return False

    def exit_app(self):
        """
        Convenience method to access the running App instance.
        """
        from kivy.app import App
        App.get_running_app().on_request_close()
        App.get_running_app().stop()


    def go_back_to_menu(self):
        from kivy.app import App
        App.get_running_app().sm.current = 'main screen'


    def get_ip_address(self):
        if self.board_connection.get_ip_address() == None:
            return ""
        else:
            return self.board_connection.get_ip_address()

    def get_port_number(self):
        if self.board_connection.get_board_port() == None:
            return ""
        else:
            return self.board_connection.get_board_port()

    def get_password(self):
        if self.board_connection.get_board_password() == None:
            return ""
        else:
            return self.board_connection.get_board_password()



