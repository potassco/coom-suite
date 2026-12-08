consistent(X)   :- user_include(X), type(X,_).
consistent(X,V) :- user_value(X,V), type(X,T), discrete(T,_), domain(T,V).
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"int"),   range(T,Min,Max), Min <= V <= Max.
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"float"), range(T,Min,Max), @check_float_range(V,Min,Max) = "True".
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,("int";"float")), not range(T,_,_).
