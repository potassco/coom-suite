% Satisfaction of binary comparison relations for numeric values in flingo
_clingcon_var(X) :- type(X,T), datatype(X,"int").
% _clingcon_var(X) :- type(X,T), discrete(T,"int").
_clingcon_var(X) :- constant(X,"int").
_clingcon_var(F) :- binary(F,X1,Op,X2), _clingcon_var(X1), _clingcon_var(X2), Op = ("+";"-";"*";"/").
_clingcon_var(F) :- unary(F,Op,X), _clingcon_var(X), Op = ("+";"-").
_clingcon_var(F) :- function(F,Agg,P), Agg = ("sum";"count").

satisfied(F) :- binary(F,X1,"=", X2), _clingcon_var(X1), _clingcon_var(X2), &sum{X1} =  X2.
satisfied(F) :- binary(F,X1,"!=",X2), _clingcon_var(X1), _clingcon_var(X2), not &sum{X1} = X2.
satisfied(F) :- binary(F,X1,">", X2), _clingcon_var(X1), _clingcon_var(X2), &sum{X1} >  X2.
satisfied(F) :- binary(F,X1,">=",X2), _clingcon_var(X1), _clingcon_var(X2), &sum{X1} >= X2.
satisfied(F) :- binary(F,X1,"<", X2), _clingcon_var(X1), _clingcon_var(X2), &sum{X1} <  X2.
satisfied(F) :- binary(F,X1,"<=",X2), _clingcon_var(X1), _clingcon_var(X2), &sum{X1} <= X2.
