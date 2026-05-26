num = 90
if num >= 10 and num <= 99:
    tens = num // 10
    units = num % 10
    digit_sum = tens + units
    
    print('сумма цифр:', digit_sum)
    
    if digit_sum <= 9:
        print('сумма однозначна')
    else:
        print('сумма двузначная')
else:
    print('не входит в диапазон от 10 до 99')