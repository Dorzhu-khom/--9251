lst = [
	['a', 'b', 'c'],
	['d', 'e', 'f'],
	['g', 'h', 'i']
]
sum = ""
for row in lst:
    for element in row:
        sum += element

print(sum)