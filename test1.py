def perfect_num(num):
    divisor = []
    for i in range(1,num):
        if num % i == 0:
            divisor.append(i)
    sum = 0
    for i in divisor:
        sum += i
    if sum == num:
        return 1
    else:
        return 0
print(perfect_num(6))
print(perfect_num(12))
print("12503030218")