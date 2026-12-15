&sum{X} = V' :- default(X,V),  default_active(X,V), datatype(X,DT), V' = @convert_constant(V,DT), DT = ("int";"float").
