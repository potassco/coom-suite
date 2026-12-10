variable_default(X,val(int,V))          :- default(X,V), include(X), datatype(X,"int").
variable_default(X,val(string,V))       :- default(X,V), include(X), datatype(X,"str").
variable_default(X,val(float,float(V))) :- default(X,V), include(X), datatype(X,"float").
