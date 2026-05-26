tst3 = [1, 2, 3, 4, 5]

res3 = []
for index3, value3 in enumerate(tst3):
    if index3 % 2 == 0:
        res3 += [value3 ** 2]
    else:
        res3 += [value3 ** 3]

print(res3)