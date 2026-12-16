% TODO: Fix to allow for expressions instead of single values
variable_default(X,val(int,@convert_constant(V,"int")))            :- default(X,V), include(X), datatype(X,"int").
variable_default(X,val(string,V))                                  :- default(X,V), include(X), datatype(X,"str").
variable_default(X,val(float,float(@convert_constant(V,"float")))) :- default(X,V), include(X), datatype(X,"float").
