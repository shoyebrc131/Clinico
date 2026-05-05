import csv
import random

case_lib = []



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

class clinical_case:
    def __init__(self, piped_row):
#        self.id = piped_row['META_ID']
#        self.profile = _profile_parser(piped_row['BASE_Matrix'])
#        self.symptoms = _symptoms_parser(piped_row['HPI_Matrix'])
#        self.exams = _exams_parser(piped_row['EXAM_Matrix'])
#        self.labs = _labs_parser(piped_row['LAB_Matrix'])
#        self.diagnosis = _diagnosis_parser(piped_row['DDX_Matrix'])
#        self.management = _management_parser(piped_row['MNG_Matrix'])
        self.feedback = _feedback_parser(piped_row['EDU_Matrix'])
#        self.time_to_critical = self.profile['ttk']

with open('clinico.tsv', 'r') as file:
    reader = csv.DictReader(file, delimiter='\t')

    #pass each row through the clinical case object and add it to the library
    for row in reader:
        case = clinical_case(row)
        case_lib.append(case)


for case in case_lib:
    print(case.feedback)
    break