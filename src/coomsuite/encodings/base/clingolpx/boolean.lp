% Satisfaction of binary comparison relations for numeric values in flingo
_lpx_var(X) :- type(X,T), numeric(T,_).
_lpx_var(X) :- type(X,T), discrete(T,("int";"float")).
_lpx_var(X) :- constant(X,("int";"float")).
_lpx_var(E) :- binary(E,X1,_,X2), _lpx_var(X1), _lpx_var(X2).
_lpx_var(E) :- unary(E,_,X), _lpx_var(X).
_lpx_var(E) :- function(E,Agg,P), Agg = ("sum";"count";"min","max").

% No body theory atoms in clingo-lpx currently
{ satisfied(E) } :- binary(E,X1,"=", X2), _lpx_var(E), defined(E).
{ satisfied(E) } :- binary(E,X1,"!=",X2), _lpx_var(E), defined(E).
{ satisfied(E) } :- binary(E,X1,">", X2), _lpx_var(E), defined(E).
{ satisfied(E) } :- binary(E,X1,">=",X2), _lpx_var(E), defined(E).
{ satisfied(E) } :- binary(E,X1,"<", X2), _lpx_var(E), defined(E).
{ satisfied(E) } :- binary(E,X1,"<=",X2), _lpx_var(E), defined(E).

strict_unsat(E) :- binary(E,_,_,_), _lpx_var(E), defined(E), not satisfied(E).

% Generate auxiliary atoms for lpx theory constraints
complement("=","!=").
complement("<",">=").
complement(">","<=").
complement(Op',Op) :- complement(Op,Op').

_theory_constraint(E,X1,Op,X2)  :- binary(E,X1,Op, X2), _lpx_var(E), satisfied(E).
_theory_constraint(E,X1,Op',X2) :- binary(E,X1,Op, X2), _lpx_var(E), strict_unsat(E), complement(Op,Op').

&sum{X1}  = X2 :- _theory_constraint(E,X1,"=",X2).
&sum{X1} >  X2 :- _theory_constraint(E,X1,">", X2).
&sum{X1} >= X2 :- _theory_constraint(E,X1,">=",X2).
&sum{X1} <  X2 :- _theory_constraint(E,X1,"<", X2).
&sum{X1} <= X2 :- _theory_constraint(E,X1,"<=",X2).

% The "!=" operator is not supported in clingo-lpx
{ _theory_constraint(E,X1,"<",X2) ; _theory_constraint(E,X1,">",X2) } = 1 :- _theory_constraint(E,X1,"!=",X2).
