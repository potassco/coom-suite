% Satisfaction of binary comparison relations for numeric values in flingo
satisfied(E) :- binary(E,X1,"=", X2), &sum{X1} =  X2.
satisfied(E) :- binary(E,X1,"!=",X2), &sum{X1} != X2.
satisfied(E) :- binary(E,X1,">", X2), &sum{X1} >  X2.
satisfied(E) :- binary(E,X1,">=",X2), &sum{X1} >= X2.
satisfied(E) :- binary(E,X1,"<", X2), &sum{X1} <  X2.
satisfied(E) :- binary(E,X1,"<=",X2), &sum{X1} <= X2.

defined(E) :- binary(E,X1,_,X2), &df{X1}, &df{X2}.
