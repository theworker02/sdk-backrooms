"""CAR-100 keypad replay. Grid turns and step sizes are illustrative."""
import argparse


def drive(keys: str) -> str:
    if not 1 <= len(keys) <= 80 or set(keys) - set("1234*0#"):
        raise ValueError("Use 1–80 keys from 1234*0#")
    x = y = heading = 0
    speed = 1
    trail = {(0, 0)}
    for key in keys:
        if key in "*0#":
            speed = "*0#".index(key) + 1
        elif key in "23":
            heading = (heading + (1 if key == "3" else -1)) % 4
        else:
            dx, dy = [(0, -1), (1, 0), (0, 1), (-1, 0)][heading]
            for _ in range(speed):
                x += dx if key == "1" else -dx
                y += dy if key == "1" else -dy
                trail.add((x, y))
    xs, ys = zip(*trail)
    def cell(a: int, b: int) -> str:
        if (a, b) == (x, y):
            return "^>v<"[heading]
        if (a, b) == (0, 0):
            return "S"
        return "." if (a, b) in trail else " "
    return "\n".join(" ".join(cell(a, b) for a in range(min(xs), max(xs)+1)).rstrip()
                     for b in range(min(ys), max(ys)+1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keys", nargs="?", default="#1131131")
    try:
        print(drive(parser.parse_args().keys))
    except ValueError as error:
        parser.error(str(error))
