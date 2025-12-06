import math
import sys

def main():
    lines = [line.strip() for line in sys.stdin.readlines()]
    problems = list(zip(*[line.split() for line in lines]))

    total = 0
    for problem in problems:
        values = [int(value) for value in problem[:-1]]
        match problem[-1]:
            case "+":
                total += sum(values)
            case "*":
                total += math.prod(values)
            case operation:
                raise ValueError(f"Invalid operation '{operation}'")

    print(f"[Part one] Grand total {total}")


if __name__ == "__main__":
    main()
