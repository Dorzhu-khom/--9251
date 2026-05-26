lst = [1, 2, 3, 4, 5]
is_all_positive = True

for el in lst:
    if el < 0:
        is_all_positive = False
        break

print(is_all_positive)

print()

