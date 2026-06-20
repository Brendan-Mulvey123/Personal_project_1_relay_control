import os
import re

# To keep the code simple each data pair should have it's own line.

def load_settings(data_to_load):
    match str(data_to_load):
        case "ip_address":
            file1 = os.path.join("data", "settings.json")
            if not os.path.isfile(file1):
                return None
            with open(file1) as f:
                for line in f:
                    line2 = line.lstrip()
                    result = line2.removeprefix("\"ip_address\":") if line2.startswith("\"ip_address\":") else None
                    if (result == None):
                        continue
                    else:
                        pattern = r'\b(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b'
                        match1 = re.findall(pattern, result)
                        if not match1:
                            return None
                        else:
                            return match1[0]
                return None

        case "port_number":
            file1 = os.path.join("data", "settings.json")
            if not os.path.isfile(file1):
                return None
            with open(file1) as f:
                for line in f:
                    line2 = line.lstrip()
                    result = line2.removeprefix("\"port_number\":") if line2.startswith("\"port_number\":") else None
                    if (result == None):
                        continue
                    else:
                        pattern = r'\d{1,5}'
                        match1 = re.findall(pattern, result)
                        if not match1:
                            return None
                        else:
                            return match1[0]
                return None

        case _:
            return None


def save_settings(value, value2="17494"):
    file1 = os.path.join("data", "settings.json")
    if os.path.exists(file1):
        os.remove(file1)
    with open(file1, 'w') as f:
        f.write(f"{{\n  \"ip_address\": \"{value}\",\n  \"port_number\": \"{value2}\",\n}}")

