% Python helper functions
#script (python)
from clingo import Number, String

def convert_constant(value,number_type):
    number = value.string.replace("_constant_","")
    if number_type.string == "int":
        return Number(int(number))
    elif number_type.string == "float":
        return number

def convert_float(value,factor):
    return String(str(value.number / factor.number))

def check_float_range(value,min,max):
    value_float = float(value.string)
    min_int = int(min.number)
    max_int = int(max.number)
    if min_int <= value_float <= max_int:
        return String("True")
    return String("False")
#end.
