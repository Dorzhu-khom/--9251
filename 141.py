month = 9

if month < 1 or month > 12:
    print('Ошибка')
else:
    if month in [12, 1, 2]:
        print('Зима')
    elif month in [3, 4, 5]:
        print('Весна')
    elif month in [6, 7, 8]:
        print('Лето')
    else:
        print('Осень')

