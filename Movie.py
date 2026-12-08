"""

--------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/499/A ---------------------------------------------

You have decided to watch the best moments of some movie. There are two buttons on your player:

Watch the current minute of the movie. By pressing this button, you watch the current minute of the movie and the player automatically proceeds to the next minute of the movie.
Skip exactly x minutes of the movie (x is some fixed positive integer). If the player is now at the t-th minute of the movie, then as a result of pressing this button, it proceeds to the minute (t + x).
Initially the movie is turned on in the player on the first minute, and you want to watch exactly n best moments of the movie, the i-th best moment starts at the li-th minute and ends at the ri-th minute (more formally, the i-th best moment consists of minutes: li, li + 1, ..., ri).

Determine, what is the minimum number of minutes of the movie you have to watch if you want to watch all the best moments?

Input
The first line contains two space-separated integers n, x (1 ≤ n ≤ 50, 1 ≤ x ≤ 10^5) — the number of the best moments of the movie and the value of x for the second button.

The following n lines contain the descriptions of the best moments of the movie, the i-th line of the description contains two integers separated by a space li, ri (1 ≤ li ≤ ri ≤ 105).

It is guaranteed that for all integers i from 2 to n the following condition holds: ri - 1 < li.

Output
Output a single number — the answer to the problem.

Input:
2 3
5 6
10 12

Output:
6
"""
n, x = map(int, input().split())
current = 1
total_watched = 0
for _ in range(n):
    l, r = map(int, input().split())

    if current < l:
        jumps = (l - current) // x
        current += jumps * x
        
    # 2. Watch from 'current' through the end of the fight 'r'
    if current <= r:
        total_watched += (r - current + 1)
        current = r + 1
            
print(total_watched)