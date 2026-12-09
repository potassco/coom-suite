datatype(X,DT) :- type(X,T), discrete(T,DT).
datatype(X,DT) :- type(X,T), numeric(T,DT).

% Generate exactly one value for each discrete attribute if it is included
{ value(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,"str").

% Auxiliary values for (non-numeric) constants
value(P,P) :- constant(P,"str").
