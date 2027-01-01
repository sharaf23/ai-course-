import sys
import time

temp = 0
if len(sys.argv) > 1:
    
    if sys.argv[1] == 'spring':
        temp = 7.5
    elif sys.argv[1] == 'summer':
        temp = 22.0    
    elif sys.argv[1] == 'autumn':
        temp  = 12.0
    elif sys.argv[1] == 'winter':
        temp = 5.0
    else:
        print("the season not found")
        sys.exit(1)
    for i in range(48):
        print(temp)
        time.sleep(1)
        if 16 > i:
            temp += .5
        elif  16 <= i <= 31:
            pass
        elif 32 <= i <= 47:
            temp -= .5
else:
    print("Please provide a season")
