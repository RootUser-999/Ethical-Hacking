
import subprocess

subprocess.run(
    ["sudo", "systemsetup", "-setremotelogin", "on"],
    check=True
)

print("SSH Remote Login enabled successfully.")
