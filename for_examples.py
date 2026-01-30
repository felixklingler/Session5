# for examples
# lets print the numbers 1 5o 28
num = 0
while num < 10:
    print(num)
    num = num + 1
    # num += 1

for i in range(10):
    print(i)

for  i in range(-10,10,2): # intial, end, step
    print(i)

# print multiplication table
for i in range(1,11):
    for j in range(i,11): # has to start with i so as to avoid i*j and j*i
        print(f"{i} * {j} = {i*j}")
    print()

