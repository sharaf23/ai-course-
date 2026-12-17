#!/usr/bin/env python3

def greetings(n = "noble stranger"):
    if n == "noble stranger":
        print('Error! It was not a name.')
    else:
        print(n)

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)
