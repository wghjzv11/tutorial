#!/bin/python3

import math
import os
import random
import re
import sys
# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""za""")
input = sys.stdin.readline
# -------------테스트용 -------------- #
S = input().strip()
try:
    num = int(S)
    print(num)
except ValueError:
    print("Bad String")