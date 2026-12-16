% Prohibit double assignments of a value to an attribute
% TODO: Needed?
% :- include(X), type(X,T), value(X,V1), value(X,V2), V1 < V2.

include(X) :- user_include(X), consistent(X).
include(X) :- user_value(X,V), consistent(X,V).
variable_assign(X,EV) :- user_value(X,V), consistent(X,V), convert_user(X,V,EV).
