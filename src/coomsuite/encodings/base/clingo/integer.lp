% Generate exactly one value for each integer attribute if it is included
{ value(X,V) : V = Min..Max } = 1 :- include(X), type(X,T), numeric(T,"int"), range(T,Min,Max).

% { value(X,V) : domain(T,V) } = 1  :- include(X), type(X,T), discrete(T,"int").
value(X,V) :- _discrete_choice(X,V), datatype(X,"int").

% Auxiliary values for numbers.
value(C,@convert_constant(C,"int")) :- constant(C,"int").
