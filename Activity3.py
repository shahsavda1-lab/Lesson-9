print('Please select your ride ')
print('1. Bike')
print('2. Car')
choice=int(input('Enter your choice: '))

if (choice==1):
    print('What type of bike? ')
    print('1. Motorcycle')
    print('2. Cycle')
    choice2=int(input('Enter your choice 2: '))
    if choice2==1:
        print('You have selected Motorcycle')
    else:
        print('You have selected cycle')
elif (choice==2):
    print('What type of Car? ')
    print('1. Lamborgini')
    print('2. Hyundai')
    choice3=int(input('Enter your choice 3: '))
    if choice3==1:
        print('You have selected Lamborgini')
    else:
        print('You have selected Hyunday')
else:
    print('Wrong CHOİCE')