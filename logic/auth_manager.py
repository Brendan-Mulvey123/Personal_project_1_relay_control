import os
import re


def load_password():
    file1 = os.path.join("data", "credentials.json")
    if not os.path.isfile(file1):
        return None
    with open(file1) as f:
        for line in f:
            line2 = line.lstrip()
            result = line2.removeprefix("\"password\":") if line2.startswith("\"password\":") else None
            if (result == None):
                continue
            else:
                pattern = r' "\s*(.*?)",\n'
                match1 = re.findall(pattern, result)
                if not match1:
                    return None
                else:
                    return match1[0]
        return None


def save_username_password(password="password"):
    file1 = os.path.join("data", "credentials.json")
    if os.path.exists(file1):
        os.remove(file1)
    with open(file1, 'w') as f:
        f.write(f"{{\n  \"password\": \"{password}\",\n}}")
