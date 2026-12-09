% Assign a value to an integer attribute if a range is given, otherwise use system-given maximum range
&dom{Min..Max} = X :- include(X), type(X,T), numeric(T,"int"), range(T,Min,Max), Min != #inf, Max != #sup.
&sum{Min} <= X     :- include(X), type(X,T), numeric(T,"int"), range(T,Min,#sup), Min != #inf.
&sum{Max} >= X     :- include(X), type(X,T), numeric(T,"int"), range(T,#inf,Max), Max != #sup.
&sum{X} = X        :- include(X), type(X,T), numeric(T,"int"), not range(T,_,_).

% &dom{Min..Max} = X :- include(X), type(X,T), discrete(T,"int"),
%                      Min = #min { V: domain(T,V) },
%                      Max = #max { V: domain(T,V) }.

{ _discrete_clingcon_var(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,"int").
&sum{V} = X :- _discrete_clingcon_var(X,V).

&sum{0} = X :- not include(X), type(X,T), numeric(T,"int").
&sum{0} = X :- not include(X), type(X,T), discrete(T,"int").

% Auxiliary values for numbers.
&sum{N} = C :- constant(C,"int"), N = @convert_constant(C,"int").
