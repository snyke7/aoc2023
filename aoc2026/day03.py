TEST_INPUTS = ['''#...#
.....
.....
.....
#...#
''', '''.#..#
.....
.....
.#..#
.....
''', '''.....
.....
.##..
.##..
.....
''', '''#.###
.##.#
##.##
.#.#.
.##.#
''', '''#..#
.##.
.##.
#..#
''', '''#...#
.....
..#.#
.....
#.#.#
''', '''#...#..
.......
..#...#
.......
#...#..
.......
..#...#
''', '''.##..
.##.#
.....
#.##.
..##.
''', '''#.#.#
.....
#.#.#
.....
#.#.#
''', '''#####
#####
#####
#####
#####
''']

TEST_INPUTS2 = ['''#...#
.....
.....
.....
#...#
''', '''.#...
....#
.....
#....
...#.
''', '''..#..
.....
#...#
.....
..#..
''', '''....#..
.......
#......
.......
......#
.......
..#....
''', '''#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
''', '''..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
''', '''#.###
.##.#
##.##
.#.#.
.##.#
''', '''#######
#######
#######
#######
#######
#######
#######
''']


def as_coords(raw_str: str):
    return {(i, j) for i, line in enumerate(raw_str.strip().splitlines()) for j, el in enumerate(line.strip()) if el == '#'}


def count_squares(tree_coords):
    max_x = max((c[0] for c in tree_coords))
    max_y = max((c[1] for c in tree_coords))
    result = 0
    for left_upper_x, left_upper_y in tree_coords:
        max_sq_size = min([max_x - left_upper_x, max_y - left_upper_y])
        for sq_size in range(1, max_sq_size + 1):
            other_corners = [
                (left_upper_x, left_upper_y + sq_size),
                (left_upper_x + sq_size, left_upper_y),
                (left_upper_x + sq_size, left_upper_y + sq_size)
            ]
            if all((c in tree_coords for c in other_corners)):
                result += 1
    return result


def count_rot_squares(tree_coords):
    max_x = max((c[0] for c in tree_coords))
    max_y = max((c[1] for c in tree_coords))
    result = 0
    for left_upper_x, left_upper_y in tree_coords:
        for y_offset in range(1, max_y - left_upper_y + 1):
            for x_offset in range(0, max_x - left_upper_x + 1):
                other_corners = [
                    (left_upper_x + x_offset, left_upper_y + y_offset),
                    (left_upper_x + y_offset, left_upper_y - x_offset),
                    (left_upper_x + x_offset + y_offset, left_upper_y + y_offset - x_offset)
                ]
                if all((c in tree_coords for c in other_corners)):
                    result += 1
    return result


def main():
    # for raw_trees in TEST_INPUTS:
    #     print(count_squares(as_coords(raw_trees)))
    # with open('input/day03.txt') as f:
    #     print(count_squares(as_coords(f.read())))

    for raw_trees in TEST_INPUTS2:
        print(count_rot_squares(as_coords(raw_trees)))
    with open('input/day03.txt') as f:
        print(count_rot_squares(as_coords(f.read())))


if __name__ == '__main__':
    main()
