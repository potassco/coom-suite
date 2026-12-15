include(X)  :- user_include(X), consistent(X).
include(X)  :- user_value(X,V), consistent(X,V).
value(X,V)  :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,"str").
&sum{VI} = X :- user_value(X,V), consistent(X,V), datatype(X,"int"), VI = @parse_int(V).
% &sum{VI} = X :- user_value(X,V), consistent(X,V), type(X,T), discrete(T,"int"), VI = @parse_int(V).
% &sum{VI} = X :- user_value(X,V), consistent(X,V), type(X,T), numeric(T,"int"), VI = @parse_int(V).
