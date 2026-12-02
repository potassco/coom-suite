% Satisfaction of binary comparison relations for numeric values in flingo
_theory_var(X) :- type(X,T), numeric(T,_).
_theory_var(X) :- type(X,T), discrete(T,"int").
_theory_var(X) :- constant(X,("int";"float")).
_theory_var(F) :- binary(F,X1,_,X2), _theory_var(X1), _theory_var(X2).
_theory_var(F) :- unary(F,_,X), _theory_var(X).
_theory_var(F) :- function(F,Agg,P), Agg = ("sum";"count";"min","max").

{ satisfied(F) } :- binary(F,X1,"=", X2), _theory_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"!=",X2), _theory_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,">", X2), _theory_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,">=",X2), _theory_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"<", X2), _theory_var(F), defined(F).
{ satisfied(F) } :- binary(F,X1,"<=",X2), _theory_var(F), defined(F).

strict_unsat(F) :- binary(F,_,_,_), _theory_var(F), defined(F), not satisfied(F).

% Generate auxiliary atoms for lpx theory constraints
complement("=","!=").
complement("<",">=").
complement(">","<=").
complement(Op',Op) :- complement(Op,Op').

_theory_constraint(F,X1,Op,X2)  :- binary(F,X1,Op, X2), _theory_var(F), satisfied(F).
_theory_constraint(F,X1,Op',X2) :- binary(F,X1,Op, X2), _theory_var(F), strict_unsat(F), complement(Op,Op').

&sum{X1}  = X2 :- _theory_constraint(F,X1,"=",X2).
&sum{X1} >  X2 :- _theory_constraint(F,X1,">", X2).
&sum{X1} >= X2 :- _theory_constraint(F,X1,">=",X2).
&sum{X1} <  X2 :- _theory_constraint(F,X1,"<", X2).
&sum{X1} <= X2 :- _theory_constraint(F,X1,"<=",X2).

% The "!=" operator is not supported in clingo-lpx
{ _theory_constraint(F,X1,"<",X2) ; _theory_constraint(F,X1,">",X2) } = 1 :- _theory_constraint(F,X1,"!=",X2).

#show satisfied/1.
#show strict_unsat/1.
