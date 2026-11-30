"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/3/A --------------------------------------

The king is left alone on the chessboard. In spite of this loneliness, he doesn't lose heart, because he has business of national importance. 
For example, he has to pay an official visit to square t. As the king is not in habit of wasting his time, he wants to get from his current position s to square t in the least number of moves. Help him to do this.

In one move the king can get to the square that has a common side or a common vertex with the square the king is currently in (generally there are 8 different squares he can move to).

Input
The first line contains the chessboard coordinates of square s, the second line — of square t.

Chessboard coordinates consist of two characters, the first one is a lowercase Latin letter (from a to h), the second one is a digit from 1 to 8.

Output
In the first line print n — minimum number of the king's moves. Then in n lines print the moves themselves. Each move is described with one of the 8: L, R, U, D, LU, LD, RU or RD.

L, R, U, D stand respectively for moves left, right, up and down (according to the picture), and 2-letter combinations stand for diagonal moves. If the answer is not unique, print any of them.

Input:
a8
h1

Output:
7
RD
RD
RD
RD
RD
RD
RD
"""
grid = {
    'a': [1, 2, 3, 4, 5, 6, 7, 8],
    'b': [1, 2, 3, 4, 5, 6, 7, 8],
    'c': [1, 2, 3, 4, 5, 6, 7, 8],
    'd': [1, 2, 3, 4, 5, 6, 7, 8],
    'e': [1, 2, 3, 4, 5, 6, 7, 8],
    'f': [1, 2, 3, 4, 5, 6, 7, 8],
    'g': [1, 2, 3, 4, 5, 6, 7, 8],
    'h': [1, 2, 3, 4, 5, 6, 7, 8]
}
startPos = input()
endPos = input()

start_col = ord(startPos[0]) - ord('a') + 1
start_row = int(startPos[1])

end_col = ord(endPos[0]) - ord('a') + 1
end_row = int(endPos[1])

moves = []
curr_col, curr_row = start_col, start_row

while (curr_col, curr_row) != (end_col, end_row):
    step = ""
    
    # Check horizontal movement (Right or Left)
    if curr_col < end_col:
        step += "R"
        curr_col += 1
    elif curr_col > end_col:
        step += "L"
        curr_col -= 1
        
    # Check vertical movement (Up or Down)
    if curr_row < end_row:
        step += "U"
        curr_row += 1
    elif curr_row > end_row:
        step += "D"
        curr_row -= 1
        
    moves.append(step)

print(len(moves))
for step in moves:
    print(step)