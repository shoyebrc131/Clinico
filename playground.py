import csv
import random

case_lib = []

def _management_parser(management_string):


    management_lib = []

    management_list = management_string.split('||')

    for management_list in management_list:
        parameters = [parameter.strip() for parameter in management_list.split('|')]

        if len(parameters) < 3:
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

class clinical_case:
    def __init__(self, piped_row):
#        self.id = piped_row['META_ID']
#        self.profile = _profile_parser(piped_row['BASE_Matrix'])
#        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
#        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
#        self.labs = _labs_parser(piped_row['LAB_Matrix'])
#        self.diagnosis = _diagnosis_parser(piped_row['DDX_Matrix'])
        self.management = _management_parser(piped_row['MNG_Matrix'])
#        self.feedback = _feedback_parser(piped_row['EDU_Matrix'])
#        self.time_to_critical = self.profile['ttk']

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)


for case in case_lib:
    print(case.management)
    break