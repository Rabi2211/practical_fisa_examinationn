def input_validation(name,programme,quiz_mark,learner_type,registered_on):
    if name == "":
        return "please enter name"
    
    elif programme == "":
        return "please enter programme"
    elif quiz_mark == "":
        return "please enter quiz mark"
    elif learner_type == "":
        return "please enter learner type"
    elif registered_on == "":
        return "please enter date of registration"
    else:
        return "learner added"
input_validation()