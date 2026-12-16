"""
for i in range(1,101):
    if i % 3 == 0 and i % 5 == 0:
        print("fizzbuzz")
    elif i % 5 == 0:
        print("buzz")
    elif i % 3 == 0:
        print("fizz")
    else:
        print(i)
        """
        
        
for i in range(1,101):
     divThree = i % 3 == 0
     divFive = i % 5 == 0
     if divThree and divFive:
         print("fizzbuzz")
     elif divFive:
         print("buzz")
     elif divThree:
         print("fizz")
     else:
         print(i)