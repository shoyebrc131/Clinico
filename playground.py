import csv
import random

case_lib = []

def _diagnosis_parser(diagnosis_string):

    diagnosis_lib = []

    diagnosis_list = diagnosis_string.split('||')

    for diagnosis_list in diagnosis_list:
        parameters = [parameter.strip() for parameter in diagnosis_list.split('|')]

        if len(parameters) < 3:
            continue

        diagnosis_profile = {
            'pathology': parameters[0],
            'logic_gate': parameters[1],
            'error_rationale': parameters[2],
        }

        diagnosis_lib.append(diagnosis_profile)

    return diagnosis_lib

class clinical_case:
    def __init__(self, piped_row):
#        self.id = piped_row['META_ID']
#        self.profile = _profile_parser(piped_row['BASE_Matrix'])
#        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
#        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
#        self.labs = _labs_parser(piped_row['LAB_Matrix'])
        self.diagnosis = _diagnosis_parser(piped_row['DDX_Matrix'])
#        self.management = _management_parser(piped_row['MNG_Matrix'])
#        self.feedback = _feedback_parser(piped_row['EDU_Matrix'])
#        self.time_to_critical = self.profile['ttk']

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)


for case in case_lib:
    print(case.diagnosis)
    break