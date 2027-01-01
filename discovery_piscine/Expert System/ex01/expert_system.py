import sys
inside = None
if len(sys.argv) > 2:
    min_temp = float(sys.argv[1])
    max_temp = float(sys.argv[2])
else:
    print('input is error')
    sys.exit(1)
for i in sys.stdin:
    outtemp = float(i)
    if inside is None:
        inside = outtemp
    print(outtemp,end=' ')
    if inside < min_temp:
        inside += .5
        print('heating','|',inside)
    elif min_temp <= inside <= max_temp:
        if inside > outtemp:
            inside -= .25
        elif inside < outtemp:
            inside += .25
        print('nothing','|',inside)
    elif inside > max_temp:
        inside -= .5
        print('cooling','|',inside)

        