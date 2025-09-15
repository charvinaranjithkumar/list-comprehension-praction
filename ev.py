a=int(input("Enter until what value you need to find the odd and even numbers: "))
odd=[i for i in range(a) if i%2!=0]
print("The list of odd numbers includes:",odd)
even=[i for i in range(a) if i%2==0]
print("The list of even numbers includes:",even)
#fruits list
fruits=["Banana","strawberry","blackberry","blueberry","raspberry"]
fruits=[x[0].upper()+x[1:] for x in fruits]
print("Fruits as proper nouns: ",fruits)