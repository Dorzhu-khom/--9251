num = 17
is_prime = True

if num < 2:
    is_prime = False
else:
    i = 2
    while i < num:
        if num % i == 0:
            is_prime = False
            break
        i += 1

print(is_prime)