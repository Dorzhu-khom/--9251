tst3 = 1234567
res = []
for el3 in str(tst3):
    if int(el3) % 2 != 0:
        res += [int(el3)]
print(res)