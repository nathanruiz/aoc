import sys
from enum import Enum
from dataclasses import dataclass

class Cell(Enum):
    EMPTY = "."
    SPLITTER = "^"
    START = "S"
    BEAM = "|"

@dataclass(frozen=True)
class Bounds:
    width: int
    height: int

    def __contains__(self, location: "Location") -> bool:
        return (
            location.x >= 0 and location.y >= 0 and
            location.x < self.width and location.y < self.height
        )

    def __iter__(self):
        for x in range(self.width):
            for y in range(self.height):
                yield Location(x, y)

@dataclass(frozen=True)
class Location:
    x: int
    y: int

    def up(self) -> "Location":
        return Location(self.x, self.y - 1)

    def down(self) -> "Location":
        return Location(self.x, self.y + 1)

    def left(self) -> "Location":
        return Location(self.x - 1, self.y)

    def right(self) -> "Location":
        return Location(self.x + 1, self.y)

class Manifold:
    start: Location
    splitters: set[Location]
    visited_splitters: set[Location]
    closed_beams: set[Location]
    open_beams: set[Location]
    bounds: Bounds

    def __init__(self, lines: list[str]) -> None:
        self.splitters = set()
        self.visited_splitters = set()
        self.closed_beams = set()
        self.open_beams = set()

        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                cell = Cell(c)
                match cell:
                    case Cell.SPLITTER:
                        self.splitters.add(Location(x, y))
                    case Cell.START:
                        self.start = Location(x, y)
                        self.open_beams.add(self.start)

        self.bounds = Bounds(
            height=len(lines),
            width=len(lines[0]),
        )

    def simulate(self) -> None:
        while self.open_beams:
            beam = self.open_beams.pop()
            self.closed_beams.add(beam)
            below = beam.down()

            if below not in self.bounds:
                continue

            if below in self.splitters:
                self.visited_splitters.add(below)
                self.open_beams.add(below.left())
                self.open_beams.add(below.right())
                continue

            self.open_beams.add(below)

    def count_paths(self) -> int:
        """
        In order to avoid simulating every path, we instead go from bottom to
        top, counting the number of times each column has been visted (the
        weight), starting at one. As we go up, hitting a splitter indicates the
        weight of the splitter's column should be updated to the sum of it's
        sides.

        Once this process it continued to the top line, we can look at the
        weight of the starting point to determine the total number of paths
        from that point.
        """
        # Create a map for the different column weights, starting them at 1.
        weights = {
            x: 1
            for x in range(self.bounds.width)
        }

        # Go up through the lines, increasing the column weights as we go.
        for y in reversed(range(self.bounds.height)):
            for splitter in self.visited_splitters:
                if splitter.y == y:
                    x = splitter.x
                    weights[x] = weights[x - 1] + weights[x + 1]

        # Get the final weight from the starting column.
        return weights[self.start.x]

    def __repr__(self) -> str:
        result = []
        for _ in range(self.bounds.height):
            result.append(["."] * self.bounds.width)

        for location in self.open_beams:
            result[location.y][location.x] = "v"

        for location in self.closed_beams:
            result[location.y][location.x] = "|"

        for location in self.visited_splitters:
            result[location.y][location.x] = "-"

        for location in self.splitters:
            result[location.y][location.x] = "^"

        return "\n".join(["".join(line) for line in result])


def main():
    lines = [line.strip() for line in sys.stdin.readlines()]
    manifold = Manifold(lines)
    manifold.simulate()

    print(f"[Part one] Number of splitters used {len(manifold.visited_splitters)}")
    print(f"[Part two] Number of possible paths {manifold.count_paths()}")

if __name__ == "__main__":
    main()
