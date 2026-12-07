from collections import Counter
import math

def read_input() -> list[str]:
    with open("input.txt") as f:
        return f.read().splitlines()

def main():
    input_lst = read_input()
    sorted_occurences = list(Counter(input_lst).most_common())

    most_common = [int(k[0]) for k in sorted_occurences[:3]]
    least_common = [int(k[0]) for k in sorted_occurences[-3:]]

    print(f"Part 1: {math.prod(most_common)}")
    print(f"Part 2: {math.prod(least_common)}")
    
if __name__ == "__main__":
    main()