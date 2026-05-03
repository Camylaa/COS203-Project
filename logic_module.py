def calculate_grade(score):
    if (100 >= score >= 90):
        return 'A'
    elif(89 >= score >= 80): 
        return 'B'
    elif(79 >= score >= 70): 
        return 'C'
    elif(69 >= score >= 60): 
        return 'D'
    elif(59 >= score >= 50): 
        return 'E'
    elif(49 >= score >= 0): 
        return 'F'
    else:
        return 'an invalid score'

    