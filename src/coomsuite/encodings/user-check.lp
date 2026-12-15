#include "base/python.lp".

% Check that variables exist
warning("not exists",X) :- user_value(X,_), not type(X,_).
warning("not exists",X) :- user_include(X), not type(X,_).

% Check variable type
% warning("not part",X) :- user_include(X), type(X,T), not part(T).
warning("not attribute",X) :- user_value(X,V), type(X,T), #false : discrete(T,_); #false : numeric(T,_).

% Check valid domain
warning("outside domain",(X,V)) :- user_value(X,V), type(X,T), discrete(T,DT), not domain(T,V), not DT = "int".
warning("outside domain",(X,V)) :- user_value(X,V), type(X,T), discrete(T,"int"), not domain(T,@parse_int(V)).

% warning("outside domain",(X,V)) :- user_value(X,V), type(X,T), numeric(T,"int"),   range(T,Min,Max), #false : Min <= V <= Max.
warning("outside domain",(X,V)) :- user_value(X,V), type(X,T), numeric(T,_), range(T,Min,Max), @check_range(V,Min,Max) = "False".

% TODO: Check max cardinality not exceeded
% For now this is covered by line 3 (only max amount of objects is grounded)

#show warning/2.
