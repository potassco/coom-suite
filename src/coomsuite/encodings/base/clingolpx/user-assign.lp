include(X)  :- user_include(X), consistent(X).
include(X)  :- user_value(X,V), consistent(X,V).
value(X,V)  :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,"str").
&sum{V} = X :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,("int";"float")).
&sum{V} = X :- user_value(X,V), consistent(X,V), type(X,T), numeric(T,_).
