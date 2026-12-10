optimize_maximizeSum(variable(X),X,P) :- maximize(X,P).
optimize_maximizeSum(Y,X,P) :- minimize(X,P), Y = operation(minus,(variable(X),())).
