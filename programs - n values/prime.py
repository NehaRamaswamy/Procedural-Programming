# Print the first 10 prime numbers

pos = 10
num = 2
count = 0

while count != pos:
    for val in range(2,int(num ** 0.5)+1):
        if num % val == 0:
            break
    else:
        count += 1
        print(num)
    num += 1
