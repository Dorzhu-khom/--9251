lst = [
	[
		[1, 3],
		[5, 7],
	],
	[
		[2, 4],
		[6, 8],
	],
]
for sub in lst:
	for sub_el in sub:
		for el in sub_el:
			print(el)