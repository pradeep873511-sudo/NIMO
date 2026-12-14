import subprocess


def bluetooth_on():
    subprocess.run("start ms-settings:bluetooth", shell=True)


def bluetooth_off():
    subprocess.run("start ms-settings:bluetooth", shell=True)