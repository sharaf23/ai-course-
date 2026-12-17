#!/usr/bin/env python3
import sys
def shrink(n):
    print(n[:8])
def enlarge(n):
    i = 8 - len(n)
    print(n+('Z'*i))



for i in sys.argv[1:]:
    if len(i) > 8:
        shrink(i)
    elif len(i) < 8:
        enlarge(i)
    elif len(i) == 8:
        print(i)
