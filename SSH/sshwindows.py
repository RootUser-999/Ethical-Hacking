
import ctypes
import subprocess
import sys

if not ctypes.windll.shell32.IsUserAnAdmin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable,
        f'"{__file__}"', None, 1
    )
    sys.exit()

commands = [
    "Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0",
    "Start-Service sshd",
    "Set-Service -Name sshd -StartupType Automatic"
]

for command in commands:
    subprocess.run(
        ["powershell", "-Command", command],
        check=True
    )

print("Good to go.")
