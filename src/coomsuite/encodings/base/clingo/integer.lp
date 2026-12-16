% Generate exactly one value for each integer attribute if it is included
{ value(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,"int").

{ value(X,V) : V = Min..Max } = 1 :- include(X), type(X,T), numeric(T,"int"), range(T,Min,Max).
:- include(X), type(X,T), numeric(T,"int"), range(T,Min,_), value(X,V), V < Min.
:- include(X), type(X,T), numeric(T,"int"), range(T,_,Max), value(X,V), V > Max.

% Auxiliary values for numbers.
value(C,@convert_constant(C,"int")) :- constant(C,"int").
