import subprocess
from getpass import getpass
import sys
import string


a = r"""                       
   __                  ________    ____           __
 /'__`\               /\_____  \  /\  _`\       /'__`\
/\ \/\ \     __  _    \/___//'/'  \ \ \/\ \    /\_\L\ \
\ \ \ \ \   /\ \/'\       /' /'    \ \ \ \ \   \/_/_\_<_
 \ \ \_\ \  \/>  </     /' /'       \ \ \_\ \    /\ \L\ \
  \ \____/   /\_/\_\   /\_/          \ \____/    \ \____/
   \/___/    \//\/_/   \//            \/___/      \/___/

        """


print(a)

print("="*52)
print("[!] important, you need to have installed macchanger")
print("="*52)

print("[*] MAC-address spoofer")

wlancard = input("[+] name of the wlan-card you wanna spoof: ")
root = getpass("[+] password to access root: ")

print("[+] starting to spoof...")


firsttry = ["sudo", "-S", "ip", "link", "set", "dev", wlancard, "down"]
secondtry = [ "sudo", "-S", "macchanger", "-r", wlancard]
thirdtry = [ "sudo", "-S", "ip", "link", "set", "dev", wlancard, "up"]

print("[~] Trying password...")

password = subprocess.run(
    firsttry,
    input=f"{root}\n",
    capture_output=True,
    text=True 
)


if f'Cannot find device "{wlancard}"'.lower() in password.stderr.lower():
    print(f"[-] wlan-card '{wlancard}' does not exist")
    print("[-] shutting down program...")
    sys.exit()
else: 
    print("[+] wlan-card found")
    print("[+] wifi turned off")
    



if "incorrect password" in password.stderr.lower():
    print("[-] root password incorrect")
    print("[-] shutting down program...")
    sys.exit()
else:
    print("[+] correct password")



password2 = subprocess.run(
    secondtry,
    input=f"{root}\n",
    capture_output=True,
    text=True 
)

print("[+] successfully spoofed mac-address")

password3 = subprocess.run(
    thirdtry,
    input=f"{root}\n",
    capture_output=True,
    text=True 
)

print("[+] wifi turned on")

print("[+] finished spoofing")
print("\n")
print(password2.stdout)
