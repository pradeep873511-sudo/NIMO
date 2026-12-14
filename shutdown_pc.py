import subprocess

def shutdown_pc():
    subprocess.run(["shutdown", "/s", "/t", "0"])