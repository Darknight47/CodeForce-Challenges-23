"""

-------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1008/B ---------------------------------

There are n rectangles in a row. You can either turn each rectangle by 90 degrees or leave it as it is. 
If you turn a rectangle, its width will be height, and its height will be width. Notice that you can turn any number of rectangles, you also can turn all or none of them. You can not change the order of the rectangles.

Find out if there is a way to make the rectangles go in order of non-ascending height. 
In other words, after all the turns, a height of every rectangle has to be not greater than the height of the previous rectangle (if it is such).

Input
The first line contains a single integer n (1 ≤ n ≤ 10^5) — the number of rectangles.

Each of the next n lines contains two integers wi and hi (1 ≤ wi, hi ≤ 10^9) — the width and the height of the i-th rectangle.

Output
Print "YES" (without quotes) if there is a way to make the rectangles go in order of non-ascending height, otherwise print "NO".

You can print each letter in any case (upper or lower).

Input:
3
3 4
4 6
3 5

Output:
YES
"""
n = int(input())
w, h = map(int, input().split())
max_height = max(w, h)
ok = True
for _ in range(n - 1):
    tw, th = map(int, input().split())
    big, small = max(tw, th), min(tw, th)
    
    if big <= max_height:
        max_height = big
    elif small <= max_height:
        max_height = small
    else:
        ok = False
        break

print("YES" if ok else "NO")