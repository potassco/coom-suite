% Definedness of expressions
defined(X) :- include(X).
defined(E) :- constant(E,_).
defined(E) :- binary(E,XL,_,XR), defined(XL), defined(XR).
defined(E) :- binary(E,XL,("+";"-"),_), defined(XL).
defined(E) :- binary(E,_,("+";"-"),XR), defined(XR).
defined(E) :- unary(E,_,E'), defined(E').
defined(E) :- function(E,_,_).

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
