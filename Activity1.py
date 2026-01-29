medical=input('Did you have a medical cause? Y or N: ')
attendance=int(input('Enter your attendance: '))
if medical=='Y':
    print('You are allowed')
else:
    if attendance >= 75:
        print('You are allowed')
    else:
        print('You are not allowed')