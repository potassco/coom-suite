&sum{X} = V' :- default(X,V), default_active(X,V), datatype(X,"int"), V' = @convert_constant(V,"int").
