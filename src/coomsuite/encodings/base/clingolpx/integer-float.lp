% Assign a value to an integer attribute if a range is given, otherwise use system-given maximum range
&dom{Min..Max} = X :- include(X), type(X,T), numeric(T,("int";"float")), range(T,Min,Max), Min != #inf, Max != #sup.
&sum{Min} <= X     :- include(X), type(X,T), numeric(T,("int";"float")), range(T,Min,#sup), Min != #inf.
&sum{Max} >= X     :- include(X), type(X,T), numeric(T,("int";"float")), range(T,#inf,Max), Max != #sup.

% Temporary fix
% TODO: Use &dom in clingo 6 similarly as in clingcon
{ _discrete_choice(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,("int";"float")).
&sum{V} = X :- _discrete_choice(X,V).

% Auxiliary values for numbers.
&sum{N} = C :- constant(C,DT), DT = ("int";"float"), N = @convert_constant(C,DT).
