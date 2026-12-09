default_active(X,V) :- default(X,V), include(X), #false : user_value(X,_), consistent(X,_).
value(X,V) :- default(X,V), default_active(X,V), datatype(X,"str").
