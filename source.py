import os
import xml.etree.ElementTree as ET
from colorama import Fore, Back, Style, init

settings_path = f'C:\\Users\\{os.environ["USERNAME"]}\\AppData\\Local\\Roblox\\GlobalBasicSettings_13.xml'

init(autoreset=True)

print(Fore.GREEN+"Hello, it's simple roblox fps unlocker")

fpscap = input(Fore.GREEN+"Please type new fpscap value >> "+Fore.RESET)

if os.path.exists(settings_path):
    root = ET.parse(settings_path)
    root.find(".//int[@name='FramerateCap']").text = fpscap
    root.write(settings_path)
    print(Back.GREEN+"Successfully!")
else:
    print(Back.RED+"Couldn't find roblox folder!")
