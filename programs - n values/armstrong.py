# 14 th armstrong number 

pos = 14
num = 0
count = 0

while count != pos:
    num1 =num
    Sum = 0
    power = len(str(num1))
    while num1 != 0:
        rem = num1 % 10
        Sum += rem ** power
        num1 //= 10
    if num == Sum:
        count += 1
        if count == pos:
            print(Sum)
    num += 1
