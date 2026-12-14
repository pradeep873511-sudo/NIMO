import subprocess

def wifi_off():
    print(">>> WIFI OFF FUNCTION CALLED <<<")
    result = subprocess.run(
        'netsh interface set interface name="Wi-Fi" admin=disabled',
        shell=True,
        capture_output=True,
        text=True
    )
    print(result.stdout)
    print(result.stderr)

def wifi_on():
    print(">>> WIFI ON FUNCTION CALLED <<<")
    result = subprocess.run(
        'netsh interface set interface name="Wi-Fi" admin=enabled',
        shell=True,
        capture_output=True,
        text=True
    )
    print(result.stdout)
    print(result.stderr)