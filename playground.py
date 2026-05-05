import csv
import random

from prototype import _symptoms_parser

case_lib = []

def _exams_parser(exams_string):

    exam_lib = []

    exam_list = exams_string.split('||')

    for exam_list in exam_list:
        parameters = [parameter.strip() for parameter in exam_list.split('|')]

        if len(parameters) < 5:
            continue

        exam_profile = {
            'physiological_system': parameters[0],
            'examination': parameters[1],
            'findings': parameters[2],
            'priority': parameters[3],
            'notes': parameters[4]
        }

        exam_lib.append(exam_profile)

    return exam_lib

class clinical_case:
    def __init__(self, piped_row):
#        self.id = piped_row['META_ID']
#        self.profile = _profile_parser(piped_row['BASE_Matrix'])
#        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
         self.exams = _exams_parser(piped_row['EXAM_Matrix'])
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
    print(case.exams)