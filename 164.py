tst = {
    '1': 'a',
    '2': 'b',
    '3': 'c',
    '4': 'd'
}

result = []
for index, value in enumerate(tst.values()):
    if index >= 3:
        break
    result += [index, value]

print(result)

print()

