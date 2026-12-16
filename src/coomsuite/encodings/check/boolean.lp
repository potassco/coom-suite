% Definedness of expressions
defined(X) :- value(X,_).
defined(E) :- binary(E,XL,_,XR), defined(XL), defined(XR).
defined(E) :- unary(E,_,E'), defined(E').

% Satisfaction of binary comparison relations
satisfied(E) :- binary(E,XL,"=", XR), VL =  VR, value(XL,VL), value(XR,VR).
satisfied(E) :- binary(E,XL,"!=",XR), VL != VR, value(XL,VL), value(XR,VR).
satisfied(E) :- binary(E,XL,">", XR), VL >  VR, value(XL,VL), value(XR,VR).
satisfied(E) :- binary(E,XL,">=",XR), VL >= VR, value(XL,VL), value(XR,VR).
satisfied(E) :- binary(E,XL,"<", XR), VL <  VR, value(XL,VL), value(XR,VR).
satisfied(E) :- binary(E,XL,"<=",XR), VL <= VR, value(XL,VL), value(XR,VR).

% Satisfaction of unary/binary logical relations
satisfied(E) :- unary(E,"!",E'), not satisfied(E').
satisfied(E) :- unary(E,"()",E'),    satisfied(E').

satisfied(E) :- binary(E,XL,"||",XR), 1 <= { satisfied(XL); satisfied(XR) }.

satisfied(E) :- binary(E,XL,"&&",XR), satisfied(XL), satisfied(XR).

% A Boolean expression is violated if it is defined and not satisfied
violated((C,E)) :- constraint((C,E),"boolean"), defined(E), not satisfied(E).
