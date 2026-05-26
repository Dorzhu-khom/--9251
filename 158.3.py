tst1 = [11, 12, 13, 14]
tst2 = [21, 22, 23, 24]
tst3 = [31, 32, 33, 34]

result = []
for el1, el2, el3 in zip(tst1, tst2, tst3):
    result += [el1 + el2 + el3]

print(result)