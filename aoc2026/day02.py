TEST_INPUT = '''obbvb
roygbv
vbgyor
vvvvvv
rybryb
vrvbvg
groovyyoyo
roygbvroygbvroygbv
'''


ORDERED = 'roygbv'


def get_distance_to_next(cur_char, next_char):
    if cur_char == next_char:
        return len(ORDERED)
    cur_idx = ORDERED.index(cur_char)
    next_idx = ORDERED.index(next_char)
    result = (next_idx - cur_idx) % len(ORDERED)
    return result


def get_total_distance(waypoints: str):
    start = 'r'
    return sum((get_distance_to_next(prev_c, next_c) for prev_c, next_c in zip(start + waypoints[:-1], waypoints)))


def get_farthest_from_with(start, counts):
    if counts[start] > 0:
        this_part = counts[start] * len(counts)
        counts[start] = 0
        return this_part + get_farthest_from_with(start, counts)
    if sum(counts.values()) == 0:
        return 0
    next_dest = max(ORDERED, key=lambda c: get_distance_to_next(start, c) if counts[c] > 0 else 0)
    one_step = get_distance_to_next(start, next_dest)
    counts[next_dest] -= 1
    return one_step + get_farthest_from_with(next_dest, counts)


def get_max_sorted_distance(waypoints: str):
    counts = {c: waypoints.count(c) for c in ORDERED}
    return get_farthest_from_with('r', counts)

def main():
    for el in TEST_INPUT.splitlines():
        print(el, get_total_distance(el), get_max_sorted_distance(el))
    with open('input/day02.txt') as f:
        el = f.read().strip()
        print(get_total_distance(el), get_max_sorted_distance(el))


if __name__ == '__main__':
    main()