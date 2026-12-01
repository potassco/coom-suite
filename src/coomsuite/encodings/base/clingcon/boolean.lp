% Satisfaction of binary comparison relations for numeric values in flingo
_theory_int(X) :- type(X,T), numeric(T,"int").
_theory_int(X) :- type(X,T), discrete(T,"int").
_theory_int(X) :- constant(X,"int").
_theory_int(F) :- binary(F,X1,Op,X2), _theory_int(X1), _theory_int(X2), Op = ("+";"-";"*";"/").
_theory_int(F) :- unary(F,Op,X), _theory_int(X), Op = ("+";"-").
_theory_int(F) :- function(F,Agg,P), Agg = ("sum";"count").

satisfied(F) :- binary(F,X1,"=", X2), _theory_int(X1), _theory_int(X2), &sum{X1} =  X2.
satisfied(F) :- binary(F,X1,"!=",X2), _theory_int(X1), _theory_int(X2), not &sum{X1} = X2.
satisfied(F) :- binary(F,X1,">", X2), _theory_int(X1), _theory_int(X2), &sum{X1} >  X2.
satisfied(F) :- binary(F,X1,">=",X2), _theory_int(X1), _theory_int(X2), &sum{X1} >= X2.
satisfied(F) :- binary(F,X1,"<", X2), _theory_int(X1), _theory_int(X2), &sum{X1} <  X2.
satisfied(F) :- binary(F,X1,"<=",X2), _theory_int(X1), _theory_int(X2), &sum{X1} <= X2.
