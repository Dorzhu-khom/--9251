tst1 = [6, 3, -2, 8, -4, 9]
for el1 in tst1:
	if el1 < 0:
		continue
	print(el1)
print()

tst2 = ['a', 'b', 'c', 'd', 'e']
res2 = ''
for ch2 in tst2:
    if ch2 == 'b':
        continue
    res2 += ch2
print(res2)