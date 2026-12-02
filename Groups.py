"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/1598/B ---------------------------------------

n students attended the first meeting of the Berland SU programming course (n is even). All students will be divided into two groups. 
Each group will be attending exactly one lesson each week during one of the five working days (Monday, Tuesday, Wednesday, Thursday and Friday), 
and the days chosen for the groups must be different. Furthermore, both groups should contain the same number of students.

Each student has filled a survey in which they told which days of the week are convenient for them to attend a lesson, and which are not.

Your task is to determine if it is possible to choose two different week days to schedule the lessons for the group (the first group will attend the lesson on the first chosen day, 
the second group will attend the lesson on the second chosen day), and divide the students into two groups, so the groups have equal sizes, and for each student, the chosen lesson day for their group is convenient.

Input
The first line contains a single integer t (1 ≤ t ≤ 10^4) — the number of testcases.

Then the descriptions of t testcases follow.

The first line of each testcase contains one integer n (2 ≤ n ≤ 1000) — the number of students.

The i-th of the next n lines contains 5 integers, each of them is 0 or 1. 
If the j-th integer is 1, then the i-th student can attend the lessons on the j-th day of the week. If the j-th integer is 0, then the i-th student cannot attend the lessons on the j-th day of the week.

Additional constraints on the input: for each student, at least one of the days of the week is convenient, the total number of students over all testcases doesn't exceed 10^5.

Output
For each testcase print an answer. If it's possible to divide the students into two groups of equal sizes and choose different days for the groups so each student can 
attend the lesson in the chosen day of their group, print "YES" (without quotes). Otherwise, print "NO" (without quotes).

Input:
2
4
1 0 0 1 0
0 1 0 0 1
0 0 0 1 0
0 1 0 1 0
2
0 0 0 1 0
0 0 0 1 0

Output:
YES
NO
"""
from itertools import combinations
cases = int(input())
for _ in range(cases):
    n = int(input())
    grid = []
    for _ in range(n):
        grid.append(list(map(int, input().split())))
    
    cols = [set() for _ in range(5)]
    idx = 0
    for row in range(n):
        for col in range(5):
            if grid[row][col] == 1:
                cols[col].add(row)

    target = n // 2
    possible = False

    # Test all 10 pairs of columns
    for col_a, col_b in combinations(cols, 2):
        only_a = len(col_a - col_b)
        only_b = len(col_b - col_a)
        total_covered = len(col_a | col_b)

        if (total_covered == n and only_a <= target  and only_b <= target):
            possible = True
            break

    print("YES" if possible else "NO")