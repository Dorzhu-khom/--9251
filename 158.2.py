tst1 = ['a', 'b', 'c']
tst2 = ['1', '2', '3']

result = []
for el1, el2 in zip(tst1, tst2):
    result += [el1, el2]

print(result)

print()

