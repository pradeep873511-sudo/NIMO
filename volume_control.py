from pycaw.pycaw import AudioUtilities


def get_volume():
    return AudioUtilities.GetSpeakers().EndpointVolume


def get_current_volume():
    volume = get_volume()
    return int(volume.GetMasterVolumeLevelScalar() * 100)


def set_volume(level):
    level = max(0, min(100, int(level)))
    get_volume().SetMasterVolumeLevelScalar(level / 100, None)
    return level


def volume_up(step=10):
    current = get_current_volume()
    return set_volume(current + step)


def volume_down(step=10):
    current = get_current_volume()
    return set_volume(current - step)


def mute_volume():
    get_volume().SetMute(1, None)


def unmute_volume():
    get_volume().SetMute(0, None)