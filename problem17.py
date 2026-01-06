# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""4
3 5
2 4
-1 -2
-1 3""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

#Write your code here
class Calculator():
    def power(self, n: int, p: int):
        if n < 0 or p < 0:
            raise ValueError("n and p should be non-negative")
        return n**p

myCalculator=Calculator()
T=int(input())
for i in range(T):
    n,p = map(int, input().split())
    try:
        ans=myCalculator.power(n,p)
        print(ans)
    except Exception as e:
        print(e)