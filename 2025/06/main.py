import math
import sys
from dataclasses import dataclass
from enum import Enum
from typing import Generator

class Operation(Enum):
    ADDITION = "+"
    MULTIPLICATION = "*"


@dataclass
class MathProblem:
    operation: Operation | None
    values: list[int]

    def __init__(self) -> None:
        self.operation = None
        self.values = []

    @classmethod
    def parse_regular(cls, lines: list[str]) -> Generator["MathProblem", None, None]:
        for segments in zip(*[line.strip().split() for line in lines]):
            current = MathProblem()
            current.values = [int(value) for value in segments[:-1]]
            current.operation = Operation(segments[-1])
            yield current

    @classmethod
    def parse_cephalopod(cls, lines: list[str]) -> Generator["MathProblem", None, None]:
        current = MathProblem()
        for line in reversed([*zip(*lines)]):
            if "".join(line).strip(" ") == "":
                yield current
                current = MathProblem()
                continue

            current.values.append(int("".join(line[:-1])))

            if line[-1] != " ":
                current.operation = Operation(line[-1])

        yield current

    def get_result(self) -> int:
        if len(self.values) == 0:
            return 0

        match self.operation:
            case Operation.ADDITION:
                return sum(self.values)
            case Operation.MULTIPLICATION:
                return math.prod(self.values)
            case operation:
                raise ValueError(f"Invalid operation '{operation}'")


def main():
    lines = [line.strip("\n") for line in sys.stdin.readlines()]

    total = 0
    for problem in MathProblem.parse_regular(lines):
        total += problem.get_result()

    print(f"[Part one] Grand total {total}")

    total = 0
    for problem in MathProblem.parse_cephalopod(lines):
        total += problem.get_result()

    print(f"[Part two] Grand total {total}")


if __name__ == "__main__":
    main()
