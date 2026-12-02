% Evaluate functions in clingcon (aggregates)
&sum{ count(X) } = 1 :- function(F,"count",P), set(P,X),     include(X).
&sum{ count(X) } = 0 :- function(F,"count",P), set(P,X), not include(X).

&sum{ count(X) : set(P,X) } = F :- function(F,"count",P).
&sum{       X  : set(P,X) } = F :- function(F,"sum",  P).

% &min{   X : set(P,X), include(X) } = F :- function(F,"min",  P).
% &max{   X : set(P,X), include(X) } = F :- function(F,"max",  P).

% Arithmetics in clingcon
&sum{ XL;  XR } = F :- binary(F,XL,"+",XR), defined(XL), defined(XR).
&sum{ XL; -XR } = F :- binary(F,XL,"-",XR), defined(XL), defined(XR).

% Defaults arithmetics if one side is undefined
&sum{  XL } = F :- binary(F,XL,"+",XR), defined(XL), not defined(XR).
&sum{  XL } = F :- binary(F,XL,"-",XR), defined(XL), not defined(XR).
&sum{  XR } = F :- binary(F,XL,"+",XR), defined(XR), not defined(XL).
&sum{ -XR } = F :- binary(F,XL,"-",XR), defined(XR), not defined(XL).

% Only linear constraints are supported
&sum{ XL*NR } = F :- binary(F,XL,"*",XR), constant(XR,DT), NR = @convert_constant(XR,DT), DT = ("int";"float").
&sum{ NL*XR } = F :- binary(F,XL,"*",XR), constant(XL,DT), NL = @convert_constant(XL,DT), DT = ("int";"float").

% TODO: Add more arithmetics (division and power)

% Unary formulas
&sum{  X } = F :- unary(F,"()",X), _lpx_var(X). % Definedness check because there exist parenthesis around Boolean formulas as well
&sum{  X } = F :- unary(F,"+", X).
&sum{ -X } = F :- unary(F,"-", X).
