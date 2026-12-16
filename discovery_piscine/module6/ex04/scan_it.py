#!/usr/bin/env python3
import sys 


if len(sys.argv) == 3:
    if sys.argv[1] in sys.argv[2]:
        print(len(sys.argv) - 1)
    else:
        print(None)
else:
    print(None)
