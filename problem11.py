import itertools
import math

# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""1 1 1 0 0 0
0 1 0 0 0 0
1 1 1 0 0 0
0 0 2 4 4 0
0 0 0 2 0 0
0 0 1 2 4 0
""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

grid = []
for _ in range(6):
    grid.append(list(map(int, input().split())))

hourglass_centers = list(itertools.product([1, 2, 3, 4], [1, 2, 3, 4]))

max_val = -math.inf
for x, y in hourglass_centers:
    hourglass_sum = (
            sum(grid[x-1][y-1:y+2]) +
            grid[x][y] +
            sum(grid[x+1][y-1:y+2])
    )
    max_val = max(hourglass_sum, max_val)

print(max_val)


