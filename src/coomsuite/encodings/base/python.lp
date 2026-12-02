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
#end.
