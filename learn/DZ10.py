money = int(input('скільки у вас грошей у кишені:'))
cost = int(input('скільки ви повинні заплатити?:'))
if money >= cost:
    print('Yes u can buy it')
else:
    print('U need',cost-money)