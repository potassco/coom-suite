#program new_constant(c,ct).
constant(c,ct).
value(c,c) :- ct = "str".
value(c,@convert_constant(c,ct)) :- ct = ("int";"float").
defined(c).
