from collections import defaultdict


TEST_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def main():
    raw_input = TEST_INPUT
    with open('input/day01.txt') as f:
        raw_input = f.read()
    nums = [int(line.strip()) for line in raw_input.splitlines() if line.strip()]
    freq_dict = defaultdict(lambda: 0)
    for num in nums:
        freq_dict[num] += 1
    freq_pairs = sorted(freq_dict.items(), key=lambda pr: pr[1], reverse=True)
    answer1 = freq_pairs[0][0] * freq_pairs[1][0] * freq_pairs[2][0]
    answer2 = freq_pairs[-1][0] * freq_pairs[-2][0] * freq_pairs[-3][0]
    print(answer1)
    print(answer2)


if __name__ == '__main__':
    main()