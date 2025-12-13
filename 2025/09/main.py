from dataclasses import dataclass
import sys

@dataclass
class Location:
    x: int
    y: int

    def __add__(self, location: "Location") -> None:
        return Location(location.x + self.x, location.y + self.y)

    def area(self, other: "Location") -> float:
        return (abs(self.x - other.x) + 1) * (abs(self.y - other.y) + 1)


def main():
    locations = []
    for line in sys.stdin.readlines():
        x, y = line.strip().split(",")
        locations.append(Location(int(x), int(y)))

    rectangles = sorted([
        (start.area(end), start, end)
        for i, start in enumerate(locations)
        for end in locations[i + 1:]
    ], key=lambda x: x[0])

    print(f"[Part one] Largest rectangle {rectangles[-1][0]}")

if __name__ == "__main__":
    main()
