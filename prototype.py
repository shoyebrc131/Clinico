import csv, random

#import the data from the csv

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
        'spo2_min': (random.randint(int(spo2_min), int(spo2_max))),
        'ttk': ttk
    }

    return patient_profile

def _symptoms_parser(symptoms_string):
    return symptoms_string.split('|')

def _exams_parser(exams_string):
    return exams_string.split('|')

def _labs_parser(labs_string):
    return labs_string.split('|')

def _diagnosis_parser(diagnosis_string):
    return diagnosis_string.split('|')

def _management_parser(management_string):
    return management_string.split('|')

def _feedback_parser(feedback_string):
    return feedback_string.split('|')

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

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)

for case in case_lib:
    print(case.id)
    print(case.profile)

    break

