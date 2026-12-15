consistent(X)   :- user_include(X), type(X,_).

consistent(X,V) :- user_value(X,V), type(X,T), discrete(T,DT), domain(T,V), not DT = "int".
consistent(X,V) :- user_value(X,V), type(X,T), discrete(T,"int"), domain(T,@parse_int(V)).

% consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"int"),   range(T,Min,Max), Min <= V <= Max.
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,_), range(T,Min,Max), @check_range(V,Min,Max) = "True".
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,("int";"float")), not range(T,_,_).
