users = {
    'user1': {'name': 'ayur', 'surname': 'kuular', 'age': 17},
    'user2': {'name': 'dothu', 'surname': 'homushku', 'age': 18},
    'user3': {'name': 'shmit', 'surname': 'saryglar', 'age': 18},
    'user4': {'name': 'kehik', 'surname': 'yonzuk', 'age': 12},
    'user5': {'name': 'natyk', 'surname': 'mongush', 'age': 67}
}

for key, value in users.items():
    print((key, value))

print()

for value in users.values():
    print(value['name'].capitalize())