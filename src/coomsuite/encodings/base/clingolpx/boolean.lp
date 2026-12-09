% Satisfaction of binary comparison relations for numeric values in flingo
_lpx_var(X) :- type(X,T), numeric(T,_).
_lpx_var(X) :- type(X,T), discrete(T,("int";"float")).
_lpx_var(X) :- constant(X,("int";"float")).
_lpx_var(F) :- binary(F,X1,_,X2), _lpx_var(X1), _lpx_var(X2).
_lpx_var(F) :- unary(F,_,X), _lpx_var(X).
_lpx_var(F) :- function(F,Agg,P), Agg = ("sum";"count";"min","max").

% No body theory atoms in clingo-lpx currently
{ satisfied(F) } :- binary(F,X1,"=", X2), _lpx_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"!=",X2), _lpx_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,">", X2), _lpx_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,">=",X2), _lpx_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"<", X2), _lpx_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"<=",X2), _lpx_var(F), defined(F).

strict_unsat(F) :- binary(F,_,_,_), _lpx_var(F), defined(F), not satisfied(F).

% Generate auxiliary atoms for lpx theory constraints
complement("=","!=").
complement("<",">=").
complement(">","<=").
complement(Op',Op) :- complement(Op,Op').

_theory_constraint(F,X1,Op,X2)  :- binary(F,X1,Op, X2), _lpx_var(F), satisfied(F).
_theory_constraint(F,X1,Op',X2) :- binary(F,X1,Op, X2), _lpx_var(F), strict_unsat(F), complement(Op,Op').

&sum{X1}  = X2 :- _theory_constraint(F,X1,"=",X2).
&sum{X1} >  X2 :- _theory_constraint(F,X1,">", X2).
&sum{X1} >= X2 :- _theory_constraint(F,X1,">=",X2).
&sum{X1} <  X2 :- _theory_constraint(F,X1,"<", X2).
&sum{X1} <= X2 :- _theory_constraint(F,X1,"<=",X2).

% The "!=" operator is not supported in clingo-lpx
{ _theory_constraint(F,X1,"<",X2) ; _theory_constraint(F,X1,">",X2) } = 1 :- _theory_constraint(F,X1,"!=",X2).
