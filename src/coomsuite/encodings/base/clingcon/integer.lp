% Assign a value to an integer attribute if a range is given, otherwise use system-given maximum range
&dom{Min..Max} = X :- include(X), type(X,T), numeric(T,"int"), range(T,Min,Max), Min != #inf, Max != #sup.
&sum{Min} <= X     :- include(X), type(X,T), numeric(T,"int"), range(T,Min,#sup), Min != #inf.
&sum{Max} >= X     :- include(X), type(X,T), numeric(T,"int"), range(T,#inf,Max), Max != #sup.
&sum{X} = X        :- include(X), type(X,T), numeric(T,"int"), not range(T,_,_).

% Temporary until clingo 6 supports below for clingo-lpx?
&dom{ V..V : domain(T,V) } = X :- include(X), type(X,T), discrete(T,"int").

&sum{0} = X :- not include(X), type(X,T), _clingcon_var(X).

% Auxiliary values for numbers.
&sum{N} = C :- constant(C,"int"), N = @convert_constant(C,"int").
