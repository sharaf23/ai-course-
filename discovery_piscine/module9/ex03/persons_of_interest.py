women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

def famous_births(n):
    sort = sorted(n.items(),key=lambda item: int(item[1]['date_of_birth']))
    for i, j in sort:
        print(j['name'],'is a great scientist born in',j['date_of_birth'])
famous_births(women_scientists)
