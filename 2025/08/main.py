import math
import sys
from dataclasses import dataclass, field

@dataclass
class JunctionBox:
    x: int
    y: int
    z: int
    connections: set["JunctionBox"] = field(init=False, default_factory=set)

    def __hash__(self):
        return hash((self.x, self.y, self.z))

    def __repr__(self):
        return repr((self.x, self.y, self.z))

    def distance(self, other: "JunctionBox") -> float:
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            (self.z - other.z) ** 2
        )

    def connect(self, other: "JunctionBox") -> None:
        self.connections.add(other)
        other.connections.add(self)

    def circuit(self) -> set["JunctionBox"]:
        open_set = {self}
        closed_set = set()

        while open_set:
            box = open_set.pop()
            closed_set.add(box)

            open_set |= box.connections
            open_set -= closed_set

        return closed_set

    def reset(self) -> None:
        self.connections = set()


def main():
    boxes = []
    for line in sys.stdin:
        x, y, z = [int(segment) for segment in line.strip().split(",")]
        boxes.append(JunctionBox(x, y, z))

    # Order build all possible links, ordered by distances.
    distances = [
        (b1.distance(b2), b1, b2)
        for i, b1 in enumerate(boxes)
        for b2 in boxes[i + 1:]
        if b1.distance(b2) > 0
    ]
    distances.sort(key=lambda v: v[0])

    # Link the closest boxes together
    for _, box1, box2 in distances[0:1000]:
        box1.connect(box2)

    # Group linked boxes into circuits
    open_boxes = set(boxes)
    circuits = []
    while open_boxes:
        circuit = open_boxes.pop().circuit()
        circuits.append(circuit)
        open_boxes -= circuit

    # Calculate scores
    score = math.prod(sorted({
        len(circuit)
        for circuit in circuits
    })[-3:])

    print(f"[Part one] Score {score}")

    # Reset the connections for all boxes
    for box in boxes:
        box.reset()

    # Link the closest boxes together until they are all part of one circuit
    for _, box1, box2 in distances:
        box1.connect(box2)

        if len(box1.circuit()) == len(boxes):
            break

    score = box1.x * box2.x

    print(f"[Part two] Score {score}")

if __name__ == "__main__":
    main()
