#!/usr/bin/env python3
import sys 
n = len(sys.argv)
s = []
if n == 2 and int(sys.argv[1]) and int(sys.argv[2]) and int(sys.argv[2]) > int(sys.argv[1]):
    for i in range(int(sys.argv[1]),int(sys.argv[2]) + 1):
        s.append(i)
    print(s)
else:
    print(None)
        