#!/usr/bin/env python3
import sys 
n = len(sys.argv)
if n < 2:
    print(None)
else:
    for i in sys.argv[1:]:
        if i.endswith('ism'):
            continue
        print(i+'ism')