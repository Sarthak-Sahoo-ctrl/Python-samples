price=int(input("enter the price : "))

if(price>=100):
    print("the price of the product is grater then 100 ")
elif(price==0):
    print("please enter a price")
elif(price<0):
    print("price is in negetive index")
else:
    print("the price is below 100")    