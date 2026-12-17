#!/usr/bin/env python3
import sys
def downcase_it(n=False):
    if n:
        return n.lower()
    else:
        return 'none'


s = len(sys.argv)
if s > 1:
    for i in range(1,s):
        print(downcase_it(sys.argv[i]))
else:
    print(downcase_it())
