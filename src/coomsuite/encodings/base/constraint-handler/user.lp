consistent(X)   :- user_include(X), type(X,_).
consistent(X,V) :- user_value(X,V), type(X,T), discrete(T,_), domain(T,V).
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"int"),     range(T,Min,Max), Min <= V <= Max.
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"int"), not range(T,_,_).

% TODO: Implement for float
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"float"),     range(T,Min,Max), Min <= V <= Max.
consistent(X,V) :- user_value(X,V), type(X,T), numeric(T,"float"), not range(T,_,_).


% Prohibit double assignments of a value to an attribute
% TODO: Needed?
:- include(X), type(X,T), value(X,V1), value(X,V2), V1 < V2.

%:- convert_user(X,V,EV), convert_user(X,V',EV'), (V,EV) < (V',EV').

include(X) :- user_include(X), consistent(X).
include(X) :- user_value(X,V), consistent(X,V).
variable_assign(X,EV) :- user_value(X,V), consistent(X,V), convert_user(X,V,EV).
