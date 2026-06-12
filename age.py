def get_age(age):
    # returns seperate answers based on response
    if not isinstance(age, int) or isinstance(age, bool):
        return "Please enter an integer (i.e. a number which does not have decimals points)"
    elif age < 12:
       return "Please enter an integer that is more than (or equal to) 12"
    elif age >= 115:
        return "Please enter an integer that is less than 115"
    else:
        return "Thank you"
# ensures code doesn't break when entered with invalid response
try:
    age = int(input("Please enter your age: "))
    print(get_age(age))

except ValueError:
    print("Please enter an integer (i.e. a number which does not have decimals points)")