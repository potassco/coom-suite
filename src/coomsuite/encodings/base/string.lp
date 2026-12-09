% Generate exactly one value for each discrete attribute if it is included
value(X,V) :- _discrete_choice(X,V), datatype(X,"str").

% Auxiliary values for (non-numeric) constants
value(P,P) :- constant(P,"str").
