# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""4
2
3
4
1""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Solution:
    def display(self, head):
        current = head
        while current:
            print(current.data, end=' ')
            current = current.next

    def insert(self, head, data):
        if not head:
            return Node(data)

        if not head.next:
            head.next = Node(data)
        else:
            self.insert(head.next, data)

        return head


mylist = Solution()
T = int(input())
head = None
for i in range(T):
    data = int(input())
    head = mylist.insert(head, data)
mylist.display(head);