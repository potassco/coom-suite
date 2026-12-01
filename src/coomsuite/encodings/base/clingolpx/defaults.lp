&sum{X} = V :- default(X,V), _theory_var(X), include(X), #false : user_value(X,_), consistent(X,_).
