&sum{X} = E :- default(X,E),  default_active(X,E), defined(E), datatype(X,("int";"float")). % definedness check?
