import screen_brightness_control as sbc


def get_current_brightness():
    """Returns current brightness (0-100)."""
    return sbc.get_brightness()[0]


def set_brightness(level):
    """Sets brightness between 0 and 100."""
    level = max(0, min(100, int(level)))
    sbc.set_brightness(level)


def brightness_up(step=10):
    """Increase brightness by the given step."""
    current = get_current_brightness()
    new_level = min(current + step, 100)
    sbc.set_brightness(new_level)
    return new_level


def brightness_down(step=10):
    """Decrease brightness by the given step."""
    current = get_current_brightness()
    new_level = max(current - step, 0)
    sbc.set_brightness(new_level)
    return new_level


if __name__ == "__main__":
    print("Current:", get_current_brightness())

    brightness_down()

    print("After:", get_current_brightness())