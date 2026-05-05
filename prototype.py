import csv, random
import string
import time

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
        'age': str(random.randint(int(age_min), int(age_max))) + ' years old',
        'sex': 'Male' if random.random() > float(profile_string[1]) else 'Female',
        'heart_rate': str(random.randint(int(hr_min), int(hr_max))) + ' bpm',
        'blood_pressure': str(random.randint(int(bp_min), int(bp_max))) + ' mmHg',
        'respiratory_rate': str(random.randint(int(rr_min), int(rr_max))) + ' breaths/min',
        'temperature': str(round(random.uniform(float(temp_min), float(temp_max)), 1)) + ' °C',
        'spo2': str(random.randint(int(spo2_min), int(spo2_max))) + ' %',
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

        if len(parameters) < 8:
            continue

        lab_profile = {
            'modality': parameters[0],
            'tier': parameters[1],
            'test_name': parameters[2],
            'value': parameters[3],
            'unit': parameters[4],
            'clinical_interpretation': parameters[5],
            'time_penalty_cost': int(parameters[6]),
            'rationale': parameters[7]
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

def present_case(active_case):
    print("Case 01:")
    print("-"*50)

    if active_case.symptoms[0]['duration'] == 1:
        time = "1 day"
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

    print(f"A {active_case.profile['age']} {active_case.profile['sex']} presents to the emergency department with {active_case.symptoms[0]['chief_complaint'].replace('_', ' ')} for {time}.")

    ## History of Presenting Complaint

    print("History of Presenting Complaint:")

    for symptom in active_case.symptoms:

        print(f"- {symptom['chief_complaint'].replace('_', ' ')}: {symptom['character'].replace('_', ' ')}, location: {symptom['location'].replace('_', ' ')}, exacerbated by: {symptom['exacerbating_factors'].replace('_', ' ')}, relieved by: {symptom['relieving_factors'].replace('_', ' ')}, and is currently {symptom['severity'].replace('_', ' ')} out of 10 in severity.")


    ## Initial Findings

    print("Initial Findings:")

    for vitals in active_case.profile:
        if vitals == 'age' or vitals == 'sex' or vitals == 'ttk':
         continue

        print(f"- {vitals.replace('_', ' ').title()}: {active_case.profile[vitals]}")

    print("-"*50)

def order_lab_tests(active_case):
    more_tests = "yes"

    while more_tests == "yes":
        available_labs = active_case.labs + active_case.distractors
        available_modalitys = set(lab['modality'] for lab in available_labs)
        random.shuffle(available_labs)

        print("Available Laboratory Tests:")

        operational_map = {}
        k = 1

        for modality in sorted(available_modalitys):

            print(f"- {modality.replace('_', ' ')}")

            for i, lab in enumerate(available_labs):
                if modality == available_labs[i]['modality']:
                    print(f"  {k}. {available_labs[i]['test_name'].replace('_', ' ')}")
                    operational_map[k] = available_labs[i]['test_name']
                    k += 1

        print(operational_map)

        lab_orders = [int(x.strip()) for x in input("Enter the numbers of the laboratory tests you would like to order, separated by commas: (e.g. 1,3,5): ").split(",")]

        print("="*50)
        print("You have ordered the following laboratory tests:")
        for order in lab_orders:
            if order not in operational_map:
                continue

            print(f"- {operational_map.get(order, 'Test not found')}")

        print("Here are your test results:")

        for order in lab_orders:
            test_name = operational_map.get(order)
            for lab in available_labs:
                if lab['test_name'] == test_name:
                    print(f"- {lab['test_name'].replace('_', ' ')}: {lab['value'].replace('_', ' ')} {lab['unit']} ({lab['clinical_interpretation'].replace('_', ' ')})")

        active_case.profile['ttk'] -= sum(lab['time_penalty_cost'] for order in lab_orders for lab in available_labs if lab['test_name'] == operational_map.get(order))
        more_tests = input("Do you want to order more tests? (yes/no): ").lower().strip()

def make_diagnosis(active_case):
    print("What is your diagnosis?:")

    available_diagnoses = random.shuffle(active_case.diagnosis)

    diagnosis_map = {}

    k = 1

    for diagnosis in active_case.diagnosis:
        print(f"{k}. {diagnosis['pathology'].replace('_', ' ')}")
        diagnosis_map[k] = diagnosis['pathology']
        k += 1

    diagnosis_input = int(input("Enter the number corresponding to your diagnosis: "))

    selected_diagnosis = diagnosis_map.get(diagnosis_input)
    if selected_diagnosis == active_case.diagnosis[0]['pathology']:
        print("Correct diagnosis!")
    else:
        print(f"Incorrect diagnosis. The correct diagnosis was: {active_case.diagnosis[0]['pathology'].replace('_', ' ')}")

    time.sleep(2)

def manage_patient(active_case):
    print("Now, let's move on to management.")

    available_management = active_case.management
    random.shuffle(available_management)

    k = 1
    management_map = {}

    for items in available_management:
        print(f"{k}. {items['intervention'].replace('_', ' ')}")
        management_map[k] = items['intervention']
        k += 1

    selected_managements = input("Enter the numbers corresponding to your chosen management interventions, separated by commas: (e.g. 1,3,5): ").split(",")

    print("You have selected the following management interventions:")

    for selection in selected_managements:
        intervention = management_map.get(int(selection.strip()))
        for management in available_management:
            if management['intervention'] == intervention:
                print(f"- {intervention.replace('_', ' ')}: {management['phase_tag'].replace('_', ' ')}")

    time.sleep(2)

def generate_feedback(active_case):

    print("="*50)

    print("Congratulations on completing the case! Let's review your performance and the rationale behind the correct answers.")
    time.sleep(2)
    print("Feedback:")

    print(f"- Pathology: {active_case.feedback[0]['meta_pathology'].replace('_', ' ')}")
    print(f"- Difficulty: {active_case.feedback[0]['difficulty'].replace('_', ' ')}")
    print(f"- Pathophysiology: {active_case.feedback[0]['pathophysiology'].replace('_', ' ')}")
    print(f"- Positive Feedback: {active_case.feedback[0]['positive_feedback'].replace('_', ' ')}")
    print(f"- Negative Feedback: {active_case.feedback[0]['negative_feedback'].replace('_', ' ')}")

    time.sleep(10)
    print("Lets review the laboratory tests that are relevant to this case and their rationales:")
    for lab in active_case.labs:
        print(f"- {lab['test_name'].replace('_', ' ')}: {lab['rationale'].replace('_', ' ')}")

    time.sleep(10)
    print(f"Lets review the management interventions for the {active_case.feedback[0]['meta_pathology'].replace('_', ' ')}:")
    for management in active_case.management:
        print(f"- {management['intervention'].replace('_', ' ')}")
        print(f"  Phase: {management['phase_tag'].replace('_', ' ')}")
        print(f"  Route of Administration: {management['route_of_administration'].replace('_', ' ')}")
        print(f"  Dosing: {management['dosing'].replace('_', ' ')}")
        print(f"  Protocol: {management['protocol'].replace('_', ' ')}")
        print(f"  Mechanism of Action: {management['mechanism_of_action'].replace('_', ' ')}")


#create a clinical case object for storing each case and its attributes

class clinical_case:
    def __init__(self, piped_row):
        self.id = piped_row['META_ID']
        self.profile = _profile_parser(piped_row['BASE_Matrix'])
        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
        self.labs = _labs_parser(piped_row['LAB_Matrix'])
        self.distractors = _labs_parser(piped_row['DISTRACTOR_Matrix'])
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
        # skip empty or repeated header rows and malformed entries
        base = row.get('BASE_Matrix')
        meta = row.get('META_ID')
        if not base or not base.strip() or meta == 'META_ID':
            continue

        case = clinical_case(row)
        case_lib.append(case)

active_case = random.choice(case_lib)

## Case Presentation

present_case(active_case)

## Actual and Distractor Laboratory Test Order Matrix

active_case.profile['ttk'] += 400

user_input = input("Are you ready to order laboratory tests? (yes/no): ").lower().strip()

if user_input == "yes":
    order_lab_tests(active_case)

print("-"*50)

make_diagnosis(active_case)

### Now management time

print("="*50)

manage_patient(active_case)

generate_feedback(active_case)

