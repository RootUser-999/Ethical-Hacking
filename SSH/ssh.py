
import subprocess

commands = [
    ["sudo", "apt", "install", "openssh-server", "-y"],
    ["sudo", "systemctl", "enable", "--now", "ssh"]
]

for command in commands:
    subprocess.run(command, check=True)

print("Good to Go")
