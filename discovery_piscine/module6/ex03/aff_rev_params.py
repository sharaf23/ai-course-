#!/usr/bin/env python3
import sys 
n = len(sys.argv) - 1
if len(sys.argv) > 2:
    while n >= 1:
        print(sys.argv[n])
        n -= 1
else:
    print(None)
