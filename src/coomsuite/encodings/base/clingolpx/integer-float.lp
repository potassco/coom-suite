% Assign a value to an integer attribute if a range is given, otherwise use system-given maximum range
&dom{Min..Max} = X :- include(X), type(X,T), numeric(T,("int";"float")), range(T,Min,Max), Min != #inf, Max != #sup.
&sum{Min} <= X     :- include(X), type(X,T), numeric(T,("int";"float")), range(T,Min,#sup), Min != #inf.
&sum{Max} >= X     :- include(X), type(X,T), numeric(T,("int";"float")), range(T,#inf,Max), Max != #sup.

&sum{V} = X :- _discrete_choice(X,V), _lpx_var(X).

% Auxiliary values for numbers.
&sum{N} = C :- constant(C,DT), DT = ("int";"float"), N = @convert_constant(C,DT).
