# -------------테스트용 -------------- #
from io import StringIO
import sys
sys.stdin = StringIO("""6""")
input = sys.stdin.readline
# -------------테스트용 -------------- #
class AdvancedArithmetic(object):
    def divisorSum(n):
        raise NotImplementedError

class Calculator(AdvancedArithmetic):
    def divisorSum(self, n):
        total_sum = 0
        for divisor in range(1, n+1):
            if n % divisor == 0:
                total_sum += divisor
        return total_sum




n = int(input())
my_calculator = Calculator()
s = my_calculator.divisorSum(n)
print("I implemented: " + type(my_calculator).__bases__[0].__name__)
print(s)