% Python helper functions
#script (python)
from clingo import Number, String

def convert_constant(value,number_type):
    number = value.string.replace("_constant_","")
    if number_type.string == "int":
        return Number(int(number))
    elif number_type.string == "float":
        print(number)
        return String(number)

def parse_int(value):
    return Number(int(value.string))

def check_range(value,min,max):
    value_float = float(value.string)
    min_int = int(min.number)
    max_int = int(max.number)
    if min_int <= value_float <= max_int:
        return String("True")
    return String("False")
#end.
