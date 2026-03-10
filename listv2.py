list = []
y = True
for i in range(4):
    x = int(input('Your grade please:'))
    list.append(x)
    if x > 5:
        print('CHEATER')
        y = False
        break 
if y == True:
    if 2 in list:
         print('ur suck')
    elif 3 in list:
        print('ur okay')
    else:
        print('ur goated')

#я ничего не меняю, ок?