"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/2294/B ---------------------------------------

Yousef starts at coordinate 0 on an infinite number line. There is a plate of Koshary at the coordinate x. Yousef wants to reach this plate using exactly k jumps.

In each jump i (1 ≤ i ≤ k), Yousef chooses a step length di∈{1,2,3} and moves from his current coordinate p to p+di. 
However, Yousef cannot use the same step length in two consecutive jumps; formally, di≠di+1 must hold for all 1≤i≤k−1.

Given x and k, determine whether there exists a valid sequence of jumps of k jumps d1,d2,…,dk such that Yousef can reach the plate of Koshary at the coordinate x.

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 10^4). The description of the test cases follows.

The only line of each test case contains two integers x and k (1 ≤ x, k ≤ 10^9) — the target coordinate and the required number of jumps.

Output
For each test case, output "YES" if Yousef can reach the plate of Koshary while satisfying the conditions, and "NO" otherwise.

You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Input:
9
3 1
2 2
6 3
7 3
9 3
6 4
12 5
13 5
10 8

Output:
YES
NO
YES
YES
NO
YES
YES
YES
NO
"""
cases = int(input())
for _ in range(cases):
    x, k = map(int, input().split())
    if(x <= 3 and k == 1):
        print("YES")
        continue

    pairs = k // 2
    if(k % 2 == 0): # even number of jumps
        min_dist = 3 * pairs
        max_dist = 5 * pairs
    else: # odd number of jumps
        min_dist = (3 * pairs) + 1
        max_dist = (5 * pairs) + 3
    if(min_dist <= x <= max_dist):
        print("YES")
    else:
        print("NO")
    print("----------------")