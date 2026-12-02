% Evaluate functions in flingo (aggregates)
&sum{ 1,X : set(P,X), include(X) } = F :- function(F,"count",P).
&sum{   X : set(P,X), include(X) } = F :- function(F,"sum",  P).
&min{   X : set(P,X), include(X) } = F :- function(F,"min",  P).
&max{   X : set(P,X), include(X) } = F :- function(F,"max",  P).

% Arithmetics in flingo
&sum{ XL;  XR } = F :- binary(F,XL,"+",XR).
&sum{ XL; -XR } = F :- binary(F,XL,"-",XR).

% Only linear constraints are supported
&sum{ XL*NR } = F :- binary(F,XL,"*",XR), constant(XR,"int"), NR = @convert_constant(XR,"int").
&sum{ NL*XR } = F :- binary(F,XL,"*",XR), constant(XL,"int"), NL = @convert_constant(XL,"int").
% TODO: Add more arithmetics (division and power)

% Unary formulas
&sus{  X } =: F :- unary(F,"()",X). % Definedness check because there exist parenthesis around Boolean formulas as well
&sum{  X } = F  :- unary(F,"+", X).
&sum{ -X } = F  :- unary(F,"-", X).
