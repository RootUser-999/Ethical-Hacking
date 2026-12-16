
import subprocess

commands = [
    ["powershell", "-Command",
     "Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0"],
    ["powershell", "-Command",
     "Start-Service sshd"],
    ["powershell", "-Command",
     "Set-Service -Name sshd -StartupType Automatic"]
]

for cmd in commands:
    subprocess.run(cmd, check=True)

print("Good To Go.")
