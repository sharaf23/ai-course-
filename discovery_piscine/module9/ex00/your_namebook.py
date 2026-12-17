persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}



def array_of_names(n):
    s = []
    for i,j in n.items():
        s.append(f'{i.capitalize()} {j.capitalize()}')
    return s


print(array_of_names(persons))
