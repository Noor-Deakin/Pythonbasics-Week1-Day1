# #WEEK1 - Python Basics 

# #print function - used to print anything in a programme 
print("Hello world")

# #variables - used to assign values in a programme can be integer
#float, string , boolean 
price = 10 
print(price)


#taking input from user => input() is used 
name = input("What is your name ? ")
print("hi " + name)
colour = input("What is your favourite colour ? ")
print(name + " likes "+ colour)

#in order to know the data type of any variable type() is used
#print(type(age))

#strings 
name = 'Jennifer'
print(name[1:-1])
#formatted strings - make programming easier 
#example 
first = "Gurnoor"
last = "Singh"
msg = f"{first} [{last}] is a coder "
print(msg)

#fx to check lenght of any string => len()

#exponentiation in python 
print(2**3)

#logical  operators (if else statements)
#comparison operators 
name = input("Please enter your name ? ")
if len(name) < 3 :
    print(f"name must be longer than 3 characters")
elif len(name) > 50:
    print(f"name must be less than 50 characters")
else : 
    print(f"{name} is good big drip")

#BUDGET SPLITTER PROGRAMME 
monthly_income = int(input("What is the monthly income ? "))
rent = int(input("please enter your rent?"))
bills = int(input("please enter your bills?"))
entertainment = int(input("please enter your entertainment spending?"))

rent_percentage = rent/monthly_income * 100
print(f"Rent takes about {rent_percentage}% of income")

bills_perc = bills/monthly_income * 100
print(f"Bills takes about {bills_perc}% of income")

entertainment_perc = entertainment/monthly_income * 100 
print(f"entertainment takes about {entertainment_perc}% of income")

savings = monthly_income - (rent + bills + entertainment)
print("savings = " + str(savings) )

#BMI CALCULATOR 
Height = float(input("Please enter your height "))
Weight = float(input("Please enter your weight "))
BMI = Weight/Height**2
print ("your BMI is "+ str(BMI))

if BMI < 18.5:
    print("You are underweight")
elif 18.5 < BMI < 24.9 : 
    print("You are normal")
else:
    print("You are overweight")


