dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

def find_the_redheads(n):
    s = []
    for i, j in n.items():
        if j == 'red':
            s.append(i)
    return s

print(find_the_redheads(dupont_family))

