def mean_is(sum,n):
    mean = sum/n
    return mean

n = int(input("enter the total no. of values: "))
values = []
sum = 0
for i in range(n):
    val = int(input("enter the value: "))
    values.append(val)
    sum +=val
ans = mean_is(sum,n)
print(ans)


