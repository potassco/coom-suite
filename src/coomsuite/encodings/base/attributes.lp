datatype(X,DT) :- type(X,T), discrete(T,DT).
datatype(X,DT) :- type(X,T), numeric(T,DT).

% Generate exactly one value for each discrete attribute if it is included
{ value(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,"str").

% TODO: Should user values be able to override this?
:- include(X), type(X,T), discrete(T,_), value(X,V), not domain(T,V).
:- include(X), type(X,T), numeric(T,"int"), range(T,Min,_), value(X,V), V < Min.
:- include(X), type(X,T), numeric(T,"int"), range(T,_,Max), value(X,V), V > Max.

% Auxiliary values for (non-numeric) constants
value(P,P) :- constant(P,"str").
