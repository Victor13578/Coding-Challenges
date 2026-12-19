fibonacci = 0
next = 1
for i in range(50):
    print(fibonacci)
    init1= fibonacci + next
    fibonacci = next
    next = init1
