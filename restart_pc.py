import subprocess

def restart_pc():
    subprocess.run(["shutdown", "/r", "/t", "0"])