def cm_to_m(height_cm):
    return height_cm / 100


def lb_to_kg(weight_lb):
    return weight_lb * 0.453592


def c_to_f(temp_c):
    return (temp_c * 9 / 5) + 32


def calculate_bmi(weight_kg, height_m):
    try:
        if height_m == 0:
            raise ZeroDivisionError("Height cannot be zero.")

        return weight_kg / (height_m ** 2)

    except (ZeroDivisionError, TypeError) as error:
        print("BMI could not be calculated:", error)
        return None


# Requirement 3: Classify the patient according to BMI
def classify_bmi(bmi):
    if bmi is None:
        return "Not Available"
    elif bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# Requirement 4: Check temperature and identify high-priority patients
def check_patient_priority(temp_f, age):
    if temp_f > 99.5 and age > 60:
        return "HIGH PRIORITY"
    elif temp_f > 99.5:
        return "Fever detected - Regular Priority"
    else:
        return "Normal temperature - Regular Priority"


# Requirement 5: Process all patients using a list of dictionaries
patients = [
    {
        "name": "Rahul",
        "age": 25,
        "weight": 70,
        "weight_unit": "kg",
        "height_cm": 175,
        "temperature_c": 37
    },
    {
        "name": "Meena",
        "age": 65,
        "weight": 150,
        "weight_unit": "lb",
        "height_cm": 160,
        "temperature_c": 38
    },
    {
        "name": "Amit",
        "age": 45,
        "weight": 82,
        "weight_unit": "kg",
        "height_cm": 180,
        "temperature_c": 36.8
    },
    {
        "name": "Sita",
        "age": 70,
        "weight": 60,
        "weight_unit": "kg",
        "height_cm": 0,       # Example to test zero-height handling
        "temperature_c": 37
    }
]


print("=" * 60)
print("             PATIENT HEALTH SCREENING REPORT")
print("=" * 60)

for patient in patients:
    try:
        # Convert weight into kilograms when it is given in pounds
        if patient["weight_unit"].lower() == "lb":
            weight_kg = lb_to_kg(patient["weight"])
        else:
            weight_kg = patient["weight"]

        # Convert height from centimetres to metres
        height_m = cm_to_m(patient["height_cm"])

        # Convert body temperature from Celsius to Fahrenheit
        temp_f = c_to_f(patient["temperature_c"])

        # Calculate BMI and find the patient's health category
        bmi = calculate_bmi(weight_kg, height_m)
        bmi_status = classify_bmi(bmi)

        # Check whether the patient needs high-priority attention
        priority_status = check_patient_priority(temp_f, patient["age"])

        print("\nPatient Name :", patient["name"])
        print("Age           :", patient["age"])
        print("Weight        :", round(weight_kg, 2), "kg")
        print("Height        :", round(height_m, 2), "m")
        print("Temperature   :", round(temp_f, 1), "°F")

        if bmi is not None:
            print("BMI           :", round(bmi, 2))
        else:
            print("BMI           : Cannot be calculated")

        print("BMI Category  :", bmi_status)
        print("Patient Status:", priority_status)
        print("-" * 60)

    except (KeyError, TypeError, ValueError) as error:
        print("\nCould not process", patient.get("name", "this patient"))
        print("Please check the patient's data:", error)
        print("-" * 60)

print("\nScreening completed for all patient records.")