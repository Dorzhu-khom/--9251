tst2= {
    '1': 'a',
    '2': 'b',
    '3': 'c',
    '4': 'd'
}

res2 = ()
for key2 in tst2:
    if key2 == '1':
        continue
    res2 += (key2,)

print(res2)