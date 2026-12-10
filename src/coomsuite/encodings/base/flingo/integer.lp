% Assign a value to an integer attribute if a range is given, otherwise use system-given maximum range
% &in{Min..Max} =: X :- include(X), type(X,T), integer(T),     range(T,Min,Max).
&sum{Min} <= X :- include(X), type(X,T), numeric(T,"int"),     range(T,Min,_), Min != #inf.
&sum{Max} >= X :- include(X), type(X,T), numeric(T,"int"),     range(T,_,Max), Max != #sup.
&sum{X} = X    :- include(X), type(X,T), numeric(T,"int"), not range(T,_,_).

% { _discrete_choice(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,"int").
% &sum{V} = X :- _discrete_choice(X,V).

% Encode discrete integer variables by generating the Min and Max
_discrete_range(T,Min,Max) :- discrete(T,"int"), Min = #min{ V : domain(T,V) }, Max = #max{ V : domain(T,V) }.
&in{Min..Max} =: X :- include(X), type(X,T), _discrete_range(T,Min,Max).

% Then exclude everything not in between
_not_in_range(T,V1,V3) :- discrete(T,"int"), domain(T,V1), domain(T,V3), V1+1 < V3, #false : domain(T,V2), V1 < V2 < V3.
:- include(X), type(X,T), _not_in_range(T,V1,V2), &sum{X} > V1, &sum{X} < V2.


% Auxiliary values for numbers.
&sum{N} = C :- constant(C,"int"), N = @convert_constant(C,"int").
