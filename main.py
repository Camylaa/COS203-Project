from input_module import get_student_data
from logic_module import calculate_grade
from output_module import display_result

name, score = get_student_data()
grade = calculate_grade(score)
display_result(name,score,grade)