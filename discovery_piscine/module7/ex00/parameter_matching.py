#!/usr/bin/env python3
import sys 

if len(sys.argv) != 2:
    print(None)
else:
    s = input("what is the parameter ?")
    if s == sys.argv[1]:
        print('good')
    else:
        print('Nope, sorry...')
