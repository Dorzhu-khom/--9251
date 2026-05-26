num = 36
result = []
i = 1
while i <= num:
    if num % i == 0:
        result += [i]
    i += 1

print(result)