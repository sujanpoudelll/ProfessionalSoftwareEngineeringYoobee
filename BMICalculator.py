#BMICalculator

def bmiOperation():
    print("*************BMI Calculator***************")
    weight = float(input("Enter your weight in Kg: "))
    height = float(input("Enter your height in meter: "))
    print("******************************************\n")
    return  weight / height ** 2

def bmiInterpretator():

    if bmiResult < 18.5:
        interpretation = "Under-weight"
         
    elif bmiResult >= 18.5 and bmiResult <= 24.9:
        interpretation = "Normal-weight"
        return interpretation
    
    elif bmiResult >= 25 and bmiResult <=29.9:
        interpretation = "Over-weight"
        return interpretation
    
    else:
        interpretation = "Obese"
        return interpretation

bmiResult = bmiOperation()
interpretation = bmiInterpretator()
print("**************BMI Result******************")
print(f"Your BMI is: {bmiResult:.2f}")
print(f"You are classified as: {interpretation}")
print("******************************************\n")


    

    


                   

