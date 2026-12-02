consistent(X)   :- user_include(X), type(X,_).
consistent(X,V) :- user_value(X,V), type(X,T), discrete(T,_), domain(T,V).
% consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,("int";"float")),     range(T,Min,Max), &sum{Min} <= V,  &sum{Max} >= V.
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"int"),     range(T,Min,Max), Min <= V <= Max.
% TOOD: Implement for float
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,("int";"float")), not range(T,_,_).

include(X)  :- user_include(X), consistent(X).
include(X)  :- user_value(X,V), consistent(X,V).
value(X,V)  :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,"str").
&sum{V} = X :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,("int";"float")).
&sum{V} = X :- user_value(X,V), consistent(X,V), type(X,T), numeric(T,_).
