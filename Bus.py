"""

--------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1153/A -----------------------------------------


It is raining heavily. But this is the first day for Serval, who just became 3 years old, to go to the kindergarten. 
Unfortunately, he lives far from kindergarten, and his father is too busy to drive him there. 
The only choice for this poor little boy is to wait for a bus on this rainy day. 
Under such circumstances, the poor boy will use the first bus he sees no matter where it goes. If several buses come at the same time, he will choose one randomly.

Serval will go to the bus station at time t , and there are n bus routes which stop at this station. 
For the i-th bus route, the first bus arrives at time si minutes, and each bus of this route comes di minutes later than the previous one.

As Serval's best friend, you wonder which bus route will he get on. If several buses arrive at the same time, you can print any of them.

Input
The first line contains two space-separated integers n and t (1 ≤ n ≤ 100, 1 ≤ t ≤ 10^5) — the number of bus routes and the time Serval goes to the station.

Each of the next n lines contains two space-separated integers si and di (1 ≤ si, di ≤ 10^5) — the time when the first bus of this route arrives and the interval between two buses of this route.

Output
Print one number — what bus route Serval will use. If there are several possible answers, you can print any of them.

Input:
2 2
6 4
9 5

Output:
1
"""
import math
n, t = map(int, input().split())
min_wait = math.inf
ans = 0
for i in range(n):
    s, d = map(int, input().split())

    if(s >= t):
        diff = s - t
    else:
        k = (t - s + d - 1) // d
        next_bus = s + k * d
        diff = next_bus - t

    if(diff < min_wait):
        min_wait = diff
        ans = i + 1
print(ans)