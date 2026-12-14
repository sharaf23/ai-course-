#!/usr/bin/env python3

original = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for n in original:
    if n > 5:
        new_list.append(n + 2)

print(original)
print(set(new_list))