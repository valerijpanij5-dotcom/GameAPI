a = int(input("введіть 1 число"))
b = int(input("введіть 2 число"))
c = int(input("введіть 3 число"))
if a == b == c:
    print("числа рівні")
else:
    if a<=b and a<=c:
        print("Число",a,"найменше")
    elif b<=a and b<=c:
        print("Число",b,"найменше")
    elif c<=a and c<=b:
        print("Число",c,"найменше")


if a>b and a>c:
    print("Число",a,"найбільше")
elif b>a and b>c:
    print("Число",b,"найбільше")
elif c>a and c>b:
    print("Число",c,"найбільше")