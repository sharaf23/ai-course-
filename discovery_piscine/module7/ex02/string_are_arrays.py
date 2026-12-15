#!/usr/bin/env python3
import sys 
n = len(sys.argv)
count = 0
if n != 2:
    print(None)
else:
    for i in sys.argv[1:]:
        if i == 'z':
            count += 1
    if count == 0:
        print(None)
    else:
        print(count*'z')
            