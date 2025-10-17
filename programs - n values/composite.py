# 6th composite number
num = 4
pos = 6
count = 0

while count != pos:
    for val in range(2,int(num ** 0.5)+1):
        if num % val == 0:
            count += 1

        if count == pos:
            print(num)
            break
    num += 1