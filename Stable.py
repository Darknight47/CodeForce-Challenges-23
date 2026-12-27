"""

----------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2305/B -------------------------------------

Rudolph the reindeer is building a wall of width m using n layers of ice bricks. Each layer is a string of m characters: '#' is a brick, and '.' is an empty cell.

You may stack the layers in any order, using each layer exactly once. A layer cannot be shifted, rotated, or flipped: its cell j always stays in column j. 
Empty layers and equal layers are allowed.

The wall is stable if every brick outside the bottom layer has a brick directly below it. Can you build a stable wall?

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 10^4). The description of the test cases follows.

The first line of each test case contains two integers n and m (1 ≤ n, m ≤ 100) — the number of layers and the width of the wall.

The next n lines contain strings s1,s2,…,sn, each of length m and consisting only of '#' and '.'. These strings describe the layers. Empty layers and equal layers are allowed.

It is guaranteed that the sum of n⋅m over all test cases does not exceed 2⋅10^5.

Output
For each test case, print "YES" if a stable wall can be built, and "NO" otherwise.

You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Input:
7
4 4
#..#
####
...#
#..#
2 2
#.
.#
1 3
...
4 1
#
.
#
.
3 3
##.
#..
.##
3 2
#.
##
..
2 3
##.
..#

Output:
YES
NO
YES
YES
NO
YES
NO
"""
cases = int(input())
solid_char = '#' 
for _ in range(cases):
    n, m = map(int, input().split())
    grid = []
    for _ in range(n):
        grid.append(input())

    sorted_rows = sorted(grid, key=lambda r: r.count('#'), reverse=True)
    ok = True
    for i in range(1, len(sorted_rows)):
        below = sorted_rows[i - 1]
        above = sorted_rows[i]

        for char_below, char_above in zip(below, above):
            if char_above == solid_char and char_below != solid_char:
                ok = False
                break
        if(not ok):
            break
    print("YES" if ok else "NO")
    print("--------------")