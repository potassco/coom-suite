% Python helper functions
#script (python)
from clingo import Number, String

def convert_int(value):
    return Number(int(value.string))

def convert_float(value,factor):
    return String(str(value.number / factor.number))
#end.
