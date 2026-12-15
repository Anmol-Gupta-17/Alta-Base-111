weight, height = map(float, input().split())

bmi = weight / (height ** 2)

print(f"BMI: {bmi:.2f}")

if bmi < 25:
    if bmi < 18.5:
        print("Underweight")
    else:
        print("Normal weight")
else:
    if bmi < 30:
        print("Overweight")
    else:
        print("Obese")
