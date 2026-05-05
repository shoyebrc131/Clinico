from prototype import active_case

print(active_case.id)

print("Case 01:")
print("-"*50)

if active_case.symptoms[0]['duration'] == 1:
    time = "day"
elif active_case.symptoms[0]['duration'] > 1 and active_case.symptoms[0]['duration'] < 7:
    count = round(active_case.symptoms[0]['duration'])
    time = f"{count} days"
elif active_case.symptoms[0]['duration'] >= 7 and active_case.symptoms[0]['duration'] < 30:
    count = round(active_case.symptoms[0]['duration'] / 7)
    time = f"{count} weeks"
elif active_case.symptoms[0]['duration'] >= 30 and active_case.symptoms[0]['duration'] < 365:
    count = round(active_case.symptoms[0]['duration'] / 30)
    time = f"{count} months"
elif active_case.symptoms[0]['duration'] >= 365:
    count = round(active_case.symptoms[0]['duration'] / 365)
    time = f"{count} years"

print(f"A {active_case.profile['age']} year old {active_case.profile['sex']} presents to the emergency department with {active_case.symptoms[0]['chief_complaint'].replace('_', ' ')} for {time}.")

print("History of Presenting Complaint:")

for symptom in active_case.symptoms:
    print(f"- {symptom['chief_complaint'].replace('_', ' ')}: {symptom['character'].replace('_', ' ')}, location: {symptom['location'].replace('_', ' ')}, exacerbated by: {symptom['exacerbating_factors'].replace('_', ' ')}, relieved by: {symptom['relieving_factors'].replace('_', ' ')}, and is currently {symptom['severity'].replace('_', ' ')} out of 10 in severity.")

print("Initial Findings:")

for vitals in active_case.profile:
    if vitals == 'age' or vitals == 'sex' or vitals == 'ttk':
        continue

    print(f"- {vitals.replace('_', ' ').title()}: {active_case.profile[vitals]}")
