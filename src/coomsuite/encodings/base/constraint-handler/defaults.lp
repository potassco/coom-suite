variable_default(X,val(int,V))          :- default(X,V), include(X), type(X,"int").
variable_default(X,val(string,V))       :- default(X,V), include(X), type(X,"str").
variable_default(X,val(float,float(V))) :- default(X,V), include(X), type(X,"float").
