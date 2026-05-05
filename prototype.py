import csv, random



#create a parser function

def _profile_parser(profile_string):
    if isinstance(profile_string, str):
        profile_string = profile_string.split('|')

    age_min, age_max = profile_string[0].split('-')
    hr_min, hr_max = profile_string[2].split('-')
    bp_min, bp_max = profile_string[3].split('-')
    rr_min, rr_max = profile_string[4].split('-')
    temp_min, temp_max = profile_string[5].split('-')
    spo2_min, spo2_max = profile_string[6].split('-')
    ttk = int(profile_string[7])

    patient_profile = {
        'age': (random.randint(int(age_min), int(age_max))),
        'sex': 'Male' if random.random() > float(profile_string[1]) else 'Female',
        'heart_rate': (random.randint(int(hr_min), int(hr_max))),
        'blood_pressure': (random.randint(int(bp_min), int(bp_max))),
        'respiratory_rate': (random.randint(int(rr_min), int(rr_max))),
        'temperature': round(random.uniform(float(temp_min), float(temp_max)), 1),
        'spo2': (random.randint(int(spo2_min), int(spo2_max))),
        'ttk': ttk
    }

    return patient_profile

def _symptoms_parser(symptoms_string):

    symptoms_lib = []
    
    for symptoms_list in symptoms_string.split('||'):
        parameters = symptoms_list.split('|')

        duration_min, duration_max = float(parameters[1].split('-')[0]), float(parameters[1].split('-')[1])

        if duration_min.is_integer() and duration_max.is_integer():
            duration = random.randint(int(duration_min), int(duration_max))
        else:
            duration = random.uniform(float(duration_min), float(duration_max))

        symptom_profile = {
        'chief_complaint': parameters[0],
        'duration': round(duration, 1),
        'character': parameters[2],
        'location': parameters[3],
        'exacerbating_factors': parameters[4],
        'relieving_factors': parameters[5],
        'severity': parameters[6]
        }

        symptoms_lib.append(symptom_profile)
    return symptoms_lib

def _exams_parser(exams_string):

    exam_lib = []

    exam_list = exams_string.split('||')

    for exam_list in exam_list:
        parameters = [parameter.strip() for parameter in exam_list.split('|')]

        if len(parameters) < 5:
            continue

        exam_profile = {
            'physiological_system': parameters[0],
            'modality': parameters[1],
            'findings': parameters[2],
            'priority': parameters[3],
            'clinical_caveat': parameters[4]
        }

        exam_lib.append(exam_profile)

    return exam_lib

def _labs_parser(labs_string):


    lab_lib = []

    lab_list = labs_string.split('||')

    for lab_list in lab_list:
        parameters = [parameter.strip() for parameter in lab_list.split('|')]

        if len(parameters) < 7:
            continue

        lab_profile = {
            'modality': parameters[0],
            'tier': parameters[1],
            'test_name': parameters[2],
            'value': parameters[3],
            'unit': parameters[4],
            'clinical_interpretation': parameters[5],
            'time_penalty_cost': int(parameters[6])
        }

        lab_lib.append(lab_profile)

    return lab_lib

def _diagnosis_parser(diagnosis_string):

    diagnosis_lib = []

    diagnosis_list = diagnosis_string.split('||')

    for diagnosis_list in diagnosis_list:
        parameters = [parameter.strip() for parameter in diagnosis_list.split('|')]

        if len(parameters) < 3:
            continue

        diagnosis_profile = {
            'pathology': parameters[0],
            'logic_gate': parameters[1].replace('_', ' '),
            'error_rationale': parameters[2].replace('_', ' ')
        }

        diagnosis_lib.append(diagnosis_profile)

    return diagnosis_lib

def _management_parser(management_string):


    management_lib = []

    management_list = management_string.split('||')

    for management_list in management_list:
        parameters = [parameter.strip() for parameter in management_list.split('|')]

        if len(parameters) < 6:
            continue

        management_profile = {
            'phase_tag': parameters[0],
            'intervention': parameters[1],
            'route_of_administration': parameters[2],
            'dosing': parameters[3],
            'protocol': parameters[4],
            'mechanism_of_action': parameters[5]
        }

        management_lib.append(management_profile)

    return management_lib

def _feedback_parser(feedback_string):


    feedback_lib = []


    parameters = [parameter.strip() for parameter in feedback_string.split('|')]


    feedback_profile = {
        'meta_pathology': parameters[0],
        'difficulty': parameters[1],
        'pathophysiology': parameters[2],
        'positive_feedback': parameters[3],
        'negative_feedback': parameters[4],
    }

    feedback_lib.append(feedback_profile)

    return feedback_lib

#create a clinical case object for storing each case and its attributes

class clinical_case:
    def __init__(self, piped_row):
        self.id = piped_row['META_ID']
        self.profile = _profile_parser(piped_row['BASE_Matrix'])
        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
        self.labs = _labs_parser(piped_row['LAB_Matrix'])
        self.diagnosis = _diagnosis_parser(piped_row['DDX_Matrix'])
        self.management = _management_parser(piped_row['MNG_Matrix'])
        self.feedback = _feedback_parser(piped_row['EDU_Matrix'])
        self.time_to_critical = self.profile['ttk']

#create a library of cliinical cases 

case_lib = []

#import the data from the csv

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)

active_case = random.choice(case_lib)

#print(active_case.id)
#print(active_case.profile)
#print(active_case.symptoms)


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
