% Evaluate functions in clingcon (aggregates)
&sum{ count(X) } = 1 :- function(E,"count",P), set(P,X),     include(X).
&sum{ count(X) } = 0 :- function(E,"count",P), set(P,X), not include(X).

&sum{ count(X) : set(P,X) } = E :- function(E,"count",P).
&sum{       X  : set(P,X) } = E :- function(E,"sum",  P).

% TODO: Min and Max

% Arithmetics in clingcon
&sum{ XL;  XR } = E :- binary(E,XL,"+",XR), defined(XL), defined(XR).
&sum{ XL; -XR } = E :- binary(E,XL,"-",XR), defined(XL), defined(XR).

% Defaults arithmetics if one side is undefined
&sum{  XL } = E :- binary(E,XL,"+",XR), defined(XL), not defined(XR).
&sum{  XL } = E :- binary(E,XL,"-",XR), defined(XL), not defined(XR).
&sum{  XR } = E :- binary(E,XL,"+",XR), defined(XR), not defined(XL).
&sum{ -XR } = E :- binary(E,XL,"-",XR), defined(XR), not defined(XL).

% Only linear constraints are supported
&sum{ XL*NR } = E :- binary(E,XL,"*",XR), constant(XR,DT), NR = @convert_constant(XR,DT), DT = ("int";"float").
&sum{ NL*XR } = E :- binary(E,XL,"*",XR), constant(XL,DT), NL = @convert_constant(XL,DT), DT = ("int";"float").

% TODO: Add more arithmetics (division and power)

% Unary expressions
&sum{  X } = E :- unary(E,"()",X), _lpx_var(X). % Definedness check because there exist parenthesis around Boolean expressions as well
&sum{  X } = E :- unary(E,"+", X).
&sum{ -X } = E :- unary(E,"-", X).
