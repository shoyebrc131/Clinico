import csv
import random

case_lib = []

def _symptoms_parser(symptoms_string):

    symptoms_lib = []
    
    for symptoms_list in symptoms_string.split('||'):
        symptoms_list = symptoms_list.strip()
        if not symptoms_list:
            continue

        parameters = [field.strip() for field in symptoms_list.split('|')]
        if len(parameters) != 7:
            continue

        duration_min_text, duration_max_text = parameters[1].split('-', 1)
        duration_min = float(duration_min_text)
        duration_max = float(duration_max_text)

        if duration_min.is_integer() and duration_max.is_integer():
            duration = random.randint(int(duration_min), int(duration_max))
        else:
            duration = random.uniform(duration_min, duration_max)

        symptom_profile = {
        'symptoms': parameters[0],
        'duration': duration,
        'characteristics': parameters[2],
        'location': parameters[3],
        'exacerbating_factors': parameters[4],
        'relieving_factors': parameters[5],
        'severity': parameters[6]
        }

        symptoms_lib.append(symptom_profile)
    return symptoms_lib

class clinical_case:
    def __init__(self, piped_row):
#        self.id = piped_row['META_ID']
#        self.profile = _profile_parser(piped_row['BASE_Matrix'])
        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
#        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
#        self.labs = _labs_parser(piped_row['LAB_Matrix'])
#        self.diagnosis = _diagnosis_parser(piped_row['DDX_Matrix'])
#        self.management = _management_parser(piped_row['MNG_Matrix'])
#        self.feedback = _feedback_parser(piped_row['EDU_Matrix'])
#        self.time_to_critical = self.profile['ttk']

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')
    print()

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)


for case in case_lib:
    print(case.symptoms)