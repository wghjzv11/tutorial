# -------------테스트용 -------------- #
from io import StringIO
import sys
sys.stdin = StringIO("""3
1 2 3""")
input = sys.stdin.readline
# -------------테스트용 -------------- #


if __name__ == '__main__':
    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))
    swap_count = 0
    # Write your code here
    for last_index in range(n-1, -1, -1):
        for i in range(last_index):
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]
                swap_count += 1
    print(f"Array is sorted in {swap_count} swaps.")
    print(f"First Element: {a[0]}")
    print(f"Last Element: {a[-1]}")
