TEST_INPUT = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
'''


TEST_INPUT2 = '''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
'''


def min_print_cost(line: str):
    for i in range(1, len(line)):
        groups = [{el for el in line[j::i] if el != '?'} for j in range(i)]
        if all((len(group) == 1 for group in groups if group)):
            return i
    return len(line)


def main():
    the_input = TEST_INPUT
    with open('input/day04.txt') as f:
        the_input = f.read()
    lines = [line.strip() for line in the_input.splitlines() if line.strip()]
    min_costs = [min_print_cost(line) for line in lines]
    print(sum(min_costs))
    print(min_print_cost(''.join(TEST_INPUT2.splitlines()).strip()))
    print(min_print_cost(''.join(the_input.splitlines()).strip()))


if __name__ == '__main__':
    main()
