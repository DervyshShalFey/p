x = int(input('Insert your age:'))
y = int(input('How many money will you spend?:'))

if x < 18:
    y = 90*y/100
    y //= 1
    y = int(y)
    print(f'Pay {y} money, u {x} years old kiddo')
elif x > 60:
    y = 85*y/100
    y //= 1
    y = int(y)
    print(f'Pay {y} money, u {x} years old not really kiddo')
else:
    y = 95*y/100
    y //= 1
    y = int(y)
    print(f'Pay {y} money, u {x} years old not really kiddo')