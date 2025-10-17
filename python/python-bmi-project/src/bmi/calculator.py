# src/bmi/calculator.py

def calculate_bmi(height_meters, weight_kg):
    if height_meters <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive numbers.")
    return weight_kg / (height_meters ** 2)

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24:
        return "Normal"
    else:
        return "Overweight"

def main():
    height = float(input("Enter your height in meters: "))
    weight = float(input("Enter your weight in kilograms: "))
    bmi = calculate_bmi(height, weight)
    category = classify_bmi(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")

if __name__ == "__main__":
    main()
