# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""3
1 2 5""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

class Difference:
    def __init__(self, a):
        self.__elements = a
        self.maximumDifference = 0

    def computeDifference(self):
        self.maximumDifference = max(self.__elements) - min(self.__elements)


_ = input()
a = [int(e) for e in input().split(' ')]

d = Difference(a)
d.computeDifference()

print(d.maximumDifference)