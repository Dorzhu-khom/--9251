lst = [
	[
		[1, 2],
		[3, 4],
	],
	[
		[5, 6],
		[7, 8],
	],
]
sum = 0
for block in lst:       
    for row in block:      
        for element in row: 
            sum += element

print(sum) 