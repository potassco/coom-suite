% Generate exactly one value for each (numeric) integer attribute if it is included
:- include(X), type(X,T), integer(T), range(T,Min,Max), not { value(X,V) : V = Min..Max } = 1.

% Auxiliary values for numbers.
value(P,N) :- number(P,N).
