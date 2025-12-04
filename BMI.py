
def calculate_bmi(weight,height):
    bmi=weight/(height**2)
    return bmi
def classify_bmi(bmi):
    if bmi<18.5:
       return "Underweight"
    elif 18.5<=bmi <24.9:
       return "Normal weight" 
    elif 25 <=bmi<29.9:
       return "Over weight"
    else:
       return "Obesity"
def main():
    weight=float(input("Enter your weight in kilogram:"))
    height=float(input("Enter your height in meters:"))
    bmi=calculate_bmi(weight,height)
    category=classify_bmi(bmi)
    print(f"your BMI is{bmi:.2f}")
    print(f"your BMI category is:{category}")
if __name__ == "__main__":
       main()