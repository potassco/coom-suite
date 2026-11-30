#program new_constant(c,ct).
constant(c,ct).
value(c,c) :- ct = "str".
value(c,N) :- ct = "int", N = @convert_int(c).
value(c,c) :- ct = "float".
defined(c).
