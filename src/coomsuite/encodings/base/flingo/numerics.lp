% Evaluate functions in flingo (aggregates)
&sum{ 1,X : set(P,X), include(X) } = E :- function(E,"count",P).
&sum{   X : set(P,X), include(X) } = E :- function(E,"sum",  P).
&min{   X : set(P,X), include(X) } = E :- function(E,"min",  P).
&max{   X : set(P,X), include(X) } = E :- function(E,"max",  P).

% Arithmetics in flingo
&sus{ XL : defined(XL);  XR : defined(XR) } =: E :- binary(E,XL,"+",XR). % , defined(E).
&sus{ XL : defined(XL); -XR : defined(XR) } =: E :- binary(E,XL,"-",XR). % , defined(E).

% Only linear constraints are supported
&sum{ XL*NR } = E :- binary(E,XL,"*",XR), constant(XR,"int"), NR = @convert_constant(XR,"int").
&sum{ NL*XR } = E :- binary(E,XL,"*",XR), constant(XL,"int"), NL = @convert_constant(XL,"int").
% TODO: Add more arithmetics (division and power)

% Unary expressions
&sus{  X } =: E :- unary(E,"()",X). % Definedness check because there exist parenthesis around Boolean expressions as well
&sum{  X } = E  :- unary(E,"+", X).
&sum{ -X } = E  :- unary(E,"-", X).
