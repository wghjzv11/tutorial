# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""Welcome to 30 Days of Code!""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

print("Hello, World.")
print(input())


