% Satisfaction of binary comparison relations for numeric values in flingo
_theory_var(X) :- type(X,T), numeric(T,_).
_theory_var(X) :- type(X,T), discrete(T,"int").
_theory_var(X) :- constant(X,("int";"float")).
_theory_var(F) :- binary(F,X1,Op,X2), _theory_var(X1), _theory_var(X2), Op = ("+";"-";"*";"/").
_theory_var(F) :- unary(F,Op,X), _theory_var(X), Op = ("+";"-").
_theory_var(F) :- function(F,Agg,P), Agg = ("sum";"count").

{ satisfied(F) } :- binary(F,X1,"=", X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).
{ satisfied(F) } :- binary(F,X1,"!=",X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).
{ satisfied(F) } :- binary(F,X1,">", X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).
{ satisfied(F) } :- binary(F,X1,">=",X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).
{ satisfied(F) } :- binary(F,X1,"<", X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).
{ satisfied(F) } :- binary(F,X1,"<=",X2), _theory_var(X1), _theory_var(X2), defined(X1), defined(X2).

&sum{X1} = X2 :-  binary(F,X1,"=", X2), _theory_var(X1), _theory_var(X2),     satisfied(F).
&sum{X1} = X2 :-  binary(F,X1,"!=",X2), _theory_var(X1), _theory_var(X2), not satisfied(F).
&sum{X1} >  X2 :- binary(F,X1,">", X2), _theory_var(X1), _theory_var(X2),     satisfied(F).
&sum{X1} >= X2 :- binary(F,X1,">=",X2), _theory_var(X1), _theory_var(X2),     satisfied(F).
&sum{X1} <  X2 :- binary(F,X1,"<", X2), _theory_var(X1), _theory_var(X2),     satisfied(F).
&sum{X1} <= X2 :- binary(F,X1,"<=",X2), _theory_var(X1), _theory_var(X2),     satisfied(F).

#show satisfied/1.
