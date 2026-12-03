def mark_validation(quiz_mark):
    if quiz_mark == 2:
        return "pass"
    elif quiz_mark == 1:
        return "at risk"
    mark_validation(quiz_mark)