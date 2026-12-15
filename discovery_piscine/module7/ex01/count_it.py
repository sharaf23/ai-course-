#!/usr/bin/env python3
import sys 
n = len(sys.argv)
i = 1
if len(sys.argv) > 1:
    print('parameter:',len(sys.argv) - 1)
    while n > i:
        print(sys.argv[i],':',len(sys.argv[i]))
        i += 1
        