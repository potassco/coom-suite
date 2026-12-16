% Generate exactly one value for each (numeric) integer attribute if it is included
:- include(X), type(X,T), numeric(T,"int"), range(T,Min,Max), not { value(X,V) : V = Min..Max } = 1.

% Auxiliary values for numbers.
value(C,@convert_constant(C,"int")) :- constant(C,"int").
