# from custom_admin.models import Result_marks

# # defining the logic for the percentage 
# def percentage(Result_marks):
    
#     subject_percentage={
#         "Math":(Result_marks.math/Result_marks.full_marks)*100,
#         "Science":(Result_marks.science/Result_marks.full_marks)*100,
#         "English":(Result_marks.english/Result_marks.full_marks)*100,
#         "Nepali":(Result_marks.nepali/Result_marks.full_marks)*100,
#         "Health":(Result_marks.health/Result_marks.full_marks)*100,
#         "Badigadmala":(Result_marks.badigadmala/Result_marks.full_marks)*100,
#         "Social":(Result_marks.social/Result_marks.full_marks)*100
#     }

    
#     total_marks=Result_marks.math+Result_marks.science + Result_marks.english + Result_marks.nepali + Result_marks.social + Result_marks.health + Result_marks.badigadmala
#     total_full_marks=Result_marks.full_marks*len(subject_percentage)
#     Overal_percentage=(total_marks/total_full_marks)*100
    
#     return subject_percentage,Overal_percentage
# def grade(percent):
#     if percent >= 90:
#         return "A+"
#     elif percent >= 80:
#         return "A"
#     elif percent >= 70:
#         return "B+"
#     elif percent >= 60:
#         return "B"
#     elif percent >= 50:
#         return "C"
#     elif percent >= 40:
#         return "D"
#     else:
#         return "F"
# subject_percentages = percentage(Result_marks)

# subject_grades = {}

# for subject, percent in subject_percentages.items():
#     subject_grades[subject] = grade(percent)


def calculate_result(student, term):
    from custom_admin.models import Subject, StudentSubject, ResultMarks

    student_class = student.student_class

    # Get all core subjects for the class
    core_subjects = Subject.objects.filter(classes=student_class, is_optional=False)

    # Get optional subjects for the student
    optional_subjects = Subject.objects.filter(studentsubject__student=student)

    # Combine all subjects
    subjects = list(core_subjects) + list(optional_subjects)

    subject_percents = {}
    total_marks_obtained = 0
    total_full_marks = 0

    for sub in subjects:
        try:
            marks = ResultMarks.objects.get(student=student, subject=sub, term=term)
            obtained = marks.marks_obtained
        except ResultMarks.DoesNotExist:
            obtained = 0

        percent = (obtained / sub.full_mark) * 100 if sub.full_mark else 0
        subject_percents[sub.name] = percent

        total_marks_obtained += obtained
        total_full_marks += sub.full_mark

    overall_percentage = (total_marks_obtained / total_full_marks) * 100 if total_full_marks else 0

    return subject_percents, overall_percentage
  