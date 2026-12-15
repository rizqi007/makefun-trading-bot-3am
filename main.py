"""Funniest 3 AM Trading Bot Status Line."""


def status_line():
    time = "3:04 AM"
    position = "down 1.8% on DOGE"
    return time, position


def main():
    time, position = status_line()
    decision = "so I doubled the position and renamed the strategy 'vibes with a stop-loss'."
    print(f"{time} status: {position}, {decision}")


if __name__ == "__main__":
    main()
