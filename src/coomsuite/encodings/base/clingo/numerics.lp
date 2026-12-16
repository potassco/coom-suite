% Evaluate aggregates
value(E,V) :- function(E,"count",P), V = #count{ X : set(P,X), include(X) }.
value(E,V) :- function(E,"sum",P), V = #sum{ V',X : set(P,X), value(X,V') }.
value(E,V) :- function(E,"min",P), V = #min{ V',X : set(P,X), value(X,V') }.
value(E,V) :- function(E,"max",P), V = #max{ V',X : set(P,X), value(X,V') }.

% Arithmetics
value(E,VL+VR) :- binary(E,XL,"+",XR), value(XL,VL), value(XR,VR).
value(E,VL-VR) :- binary(E,XL,"-",XR), value(XL,VL), value(XR,VR).
value(E,VL*VR) :- binary(E,XL,"*",XR), value(XL,VL), value(XR,VR).
value(E, V)    :- unary(E,"()",X),     value(X,V).
value(E, V)    :- unary(E,"+", X),     value(X,V).
value(E,-V)    :- unary(E,"-", X),     value(X,V).
% TODO: Add more arithmetics (division and power)

% Defaults arithmetics if one side is undefined
value(E,VL)  :- binary(E,XL,"+",XR), value(XL,VL), not value(XR,_).
value(E,VR)  :- binary(E,XL,"+",XR), value(XR,VR), not value(XL,_).
value(E,VL)  :- binary(E,XL,"-",XR), value(XL,VL), not value(XR,_).
value(E,-VR) :- binary(E,XL,"-",XR), value(XR,VR), not value(XL,_).
% TODO: More rules for multiplication?
