% The target variable is not defined
default_disabled(X,E) :- default(X,E), not include(X).

% There is a consistent user value, overwriting the default
default_disabled(X,E) :- default(X,E), user_value(X,_), consistent(X,_).

% TODO: What should happen if default is not in the correct range?


default_active(X,E) :- default(X,E), not default_disabled(X,E).

value(X,V) :- default(X,E), default_active(X,E), value(E,V), datatype(X,"str").
