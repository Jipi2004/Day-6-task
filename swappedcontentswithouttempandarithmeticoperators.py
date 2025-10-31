a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
print("value of a before swapping: ",a)
print("value of b before swapping: ",b)
a=a^b
b=a^b
a=a^b
print("value of a after swapping: ",a)
print("value of b after swapping: ",b)