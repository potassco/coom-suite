&sum{X} = V :- default(X,V), _lpx_var(X), include(X), #false : user_value(X,_), consistent(X,_).
