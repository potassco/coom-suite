include(X) :- user_include(X), consistent(X).
include(X) :- user_value(X,V), consistent(X,V).
value(X,           V)  :- user_value(X,V), consistent(X,V), not datatype(X,"int").
value(X,@parse_int(V)) :- user_value(X,V), consistent(X,V),     datatype(X,"int").
