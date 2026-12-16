value(X,V) :- default(X,E), default_active(X,E), value(E,V), datatype(X,"int").
