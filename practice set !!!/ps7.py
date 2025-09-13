# question-01
# n=int(input("enter a number: "))
# for i in range(1,11):
#     j=n*i
#     print(j)


# question-02

# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for items in l:
#     if (items.startswith("S")):
#         print(f"good morning {items}")


# question-03


# n=int(input("enter a number: "))
# i=1
# while(i<11):
#     print(n*i)
#     i+=1

# question-04

n=int(input("enter a number: "))

for i in range(2,n):
    if (n%i) == 0 :
        print("number is nnot prime")
        break
else:
    print("nmber is prime")