import socket

class Relay_board_networking():
    def __init__(self):
        # Load variables
        self.Relay_Board_Ip_address = None
        self.Relay_Board_port = None
        self.Relay_Board_Password = None
        self.s = None
        self.Board_connected = False


# Connect to relay board.  Called after user selects saved board to connect to or gives new board connection info or to check if board is still connected.
# Return 0 for sucess,  Return 1 if password required and not set.  Return 2 if password is incorrect.  Return 3 for connection failed.  Return 4 for any other error.
    def Connect_to_relay_board(self):
        if (self.Relay_Board_Ip_address == None or self.Relay_Board_port == None):
            return 4
        if (self.s == None):
            self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.s.settimeout(5)
            try:
                self.s.connect((self.Relay_Board_Ip_address, int(self.Relay_Board_port)))
            except socket.timeout:
                self.close_connection()
                return 3
            except socket.error as e:
                self.close_connection()
                return 3

        if not (self.write("\x7A")):
            self.close_connection()
            return 4
        data = self.read(1)
        if (data[0] == "False"):
            self.close_connection()
            return 4
        elif (data[0] == 00):
            #password login enabled and required.
            if (self.Relay_Board_Password == None):
                self.close_connection()
                return 1
            if not (self.Send_password()):
                self.close_connection()
                return 2
        self.Board_connected = True
        return 0

# Can return result from Connect_to_relay_board.  Result 10 is relay off. Result 11 is relay on.
    def Get_update_from_relay_board(self):
        connection = self.Connect_to_relay_board()
        if (connection != 0):
            return connection
        if not (self.write("\x24")):
            return 4
        data = self.read(1)
        if (data[0] == 0 or data[0] == 2):
            return 10
        elif (data[0] == 1 or data[0] == 3):
            return 11
        else:
            return 4

    def set_relay(self, new_state):
        connection = self.Connect_to_relay_board()
        if (connection != 0):
            return connection
        if (new_state == "on"):
            if not (self.write("\x20\x01\x00")):
                return 4
        elif (new_state == "off"):
            if not (self.write("\x21\x01\x00")):
                return 4
        result = self.read(1)
        if (result == 0):
            return 0
        else:
            return 4

    def write(self, mesg):
        try:
            self.s.sendall(mesg.encode())
        except Exception as e:
            print("Error writing message")
            return False
        return True

    def read(self, readnum):
        chunks = []
        bytes_recd = 0
        while bytes_recd < readnum:
            chunk = self.s.recv(min(readnum - bytes_recd, 2048))
            if chunk == '':
                print("Error reading message")
                return ["False"]
                #raise RuntimeError("socket connection broken")
            chunks.extend(chunk)
            bytes_recd = bytes_recd + len(chunk)
        return chunks

    def Send_password(self):
        password1 = '\x79' + self.Relay_Board_Password
        self.write(password1)
        result = self.read(1)
        if (result[0] == 1):
            print("Password success")
            return True
        else:
            print("Password failure")
            return False

    def set_ip_address(self, ip_address):
        self.Relay_Board_Ip_address = ip_address

    def set_board_port(self, port):
        self.Relay_Board_port = port

    def set_board_password(self, password):
        self.Relay_Board_Password = password

    def get_ip_address(self):
        return self.Relay_Board_Ip_address

    def get_board_port(self):
        return self.Relay_Board_port

    def get_board_password(self):
        return self.Relay_Board_Password

    def is_board_connected(self):
        return self.Board_connected

    def close_connection(self):
        if self.Board_connected:
            self.write("\x7b")
            tmp = self.read(1)
        self.s.close()
        self.Board_connected = False
        self.s = None
