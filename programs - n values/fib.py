# Print the fibonacci number for a required position
pos = 6
first = 0
second = 1

if pos > 0:
    if pos == 1 or pos == 2:
        print(pos-1)
    else:
        for val in range(pos-2):
            Sum = first + second
            first , second = second, Sum
        print(Sum)            
else:
    print('Not Possible')


# Using Functions

def Fib(pos, first = 0,second = 1):
    if pos > 0:
        if pos == 1 or pos == 2:
            return pos - 1 
        else:
            for val in range(pos - 2):
                Sum = first + second
                first,second = second, Sum
            return Sum
    else:
        return 'Not Possible'

pos = 6
print(Fib(pos))

# Recursion

def Fibn(pos):
    if pos == 1 or pos == 2:
        return pos - 1
    return Fibn(pos - 1) + Fibn(pos -2)

pos = 6
print(Fibn(pos))