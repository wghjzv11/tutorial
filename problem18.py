import sys

# -------------테스트용 -------------- #
from io import StringIO
from typing import SupportsIndex

sys.stdin = StringIO("""yes""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

class Solution:
    # Write your code here
    def __init__(self):
        self.stack = []
        self.queue = []

    # stack
    def pushCharacter(self, s):
        self.stack.append(s)

    # stack
    def popCharacter(self):
        return self.stack.pop()

    # queue
    def enqueueCharacter(self, s):
        self.queue.insert(0, s)

    # queue
    def dequeueCharacter(self):
        return self.queue.pop()

# read the string s
s = input()
# Create the Solution class object
obj = Solution()

l = len(s)
# push/enqueue all the characters of string s to stack
for i in range(l):
    obj.pushCharacter(s[i])
    obj.enqueueCharacter(s[i])

isPalindrome = True
'''
pop the top character from stack
dequeue the first character from queue
compare both the characters
'''
for i in range(l // 2):
    if obj.popCharacter() != obj.dequeueCharacter():
        isPalindrome = False
        break
# finally print whether string s is palindrome or not.
if isPalindrome:
    print("The word, " + s + ", is a palindrome.")
else:
    print("The word, " + s + ", is not a palindrome.")