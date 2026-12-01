% Generate exactly one value for each integer attribute if it is included
float_factor(T,10**P) :- numeric(T,"float"), float_precision(T,P).
float_domain(T,@convert_float(V,F)) :- numeric(T,"float"), range(T,Min,Max), float_factor(T,F), V = Min*F..Max*F.

{ value(X,V) : float_domain(T,V) } = 1 :- include(X), type(X,T), numeric(T,"float").

{ value(X,V) : domain(T,V) }      = 1  :- include(X), type(X,T), discrete(T,"float").

% Auxiliary values for numbers.
value(P,P) :- constant(P,"float").
