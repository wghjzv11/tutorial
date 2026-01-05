import math
# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""13""")
input = sys.stdin.readline
# -------------테스트용 -------------- #
n = int(input())
max_binary_digit = int(math.log2(n))

max_consecutive = 1
current_consecutive = 0
for r in range(max_binary_digit, -1, -1):
    bit_weight = 1 << r
    if n >= bit_weight:
        n -= bit_weight
        current_consecutive += 1
        max_consecutive = max(max_consecutive, current_consecutive)
    else:
        current_consecutive = 0
print(max_consecutive)










