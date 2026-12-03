#1
def square(number):
    return number*number
number = float(input("Enter a number: "))
result = square(number)
print("The square of",number,"is:",result)

#2
def highestmarks(marks):
    return max(marks)

marks = [13,214,35,657,978,23,445]
highest = highestmarks(marks)
print("The highest mark is: ",highest)

#3
def greet_user():
    name = input("Enter first and last name: ")
    space = name.find(" ")
    first_name = name[:space].capitalize()
    last_name = name[space+1:].capitalize()
    print(f"Hi {first_name} {last_name}")

greet_user()

#4
Conversion = True
while Conversion:
    temperature = input("Enter temperature (e.g. F50 or C87): ")
    if temperature.startswith("C"):
        celsius = float(temperature[1:])
        fahrenheit = (celsius * 9 / 5) + 32
        print (f"{temperature} in celsius is F{fahrenheit:.2f}")
        Conversion = False

    elif temperature.startswith("F"):
        fahrenheit = float(temperature[1:])
        celsius = (fahrenheit - 32) * 5 / 9
        print (f"{temperature} in fahrenheit is C{celsius:.2f}")
        Conversion = False
        
    else:
        print("Incorrect format. Please use correct prefix")