Project description.
Python3 project to control a robot-electronics, ETH002 relay board.
https://www.robot-electronics.co.uk/products/relay-modules/ethernet-relay/eth002b.html

Only the first relay is used, second relay is ignored.
The UI should contain a way to set the ip address of the relay board to connect to and a popup to ask for for username and password if required which can be saved to and read from local disk.  Encryption optional as the password is transmitted unencrypted anyway.
An on/off button for the relay.  Turns on or off the relay immediately.  Relay is not turned off automatically if this button is pressed to turn on disabling turn off timers.  Using this button to turn off the relay turns off the relay immediately and disables any timer to turnoff.

A turn on button with timer for the relay. Relay is turned off after 20 minutes. Overrides the on/off button if pressed last.
Status indicator if relay is on or off.
Indicator if timer is active and if active time remaining until relay is turned off.
On/Off button for scheduler.

A weekly scheduler Monday to Sunday that allows the user to pick to the nearest 15 minutes when the relay should be turned on.  Relay is turned off after 20 minutes from last time set to turn on.  Disabled if scheduler is set to off or main on/off button used to turn relay on.
Weekly schedule can be saved to local disk and loaded from a file saved to disk.


To run:
1. Setup a local environment running python3 with the kivy libaries installed.
2. Download the git repo.
3. Run  `python3 main.py` from the root of the directory.

Screenshots:

![main menu](assets/Relay_control1.png)
![connection screen](assets/Relay_control2.png)
![scheduler screen](assets/Relay_control3.png)
