% Generate exactly one value for each discrete attribute if it is included
:- include(X), type(X,T), discrete(T), not { value(X,V) : domain(T,V) } = 1.

% Auxiliary values for (non-numeric) constants
value(P,P) :- constant(P).
