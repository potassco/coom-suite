% Derive whether a table row is not hit (satisfied)
hit(C,ID,(Col,Row)) :- allow(C,ID,(Col,Row),V), column(C,ID,Col,X), value(X,V).

% No body theory atoms in clingo-lpx currently
% Guess hit statements and link them to satisfaction of the variables below
{ hit(C,ID,(Col,Row),V) : allow(C,ID,(Col,Row),V) } 1 :- allow(C,ID,(Col,Row),_), column(C,ID,Col,X), _lpx_var(X), include(X).

% If one value is hit, also derive hit for all other occurrences of that value in the same column
hit(C,ID,(Col,Row'),V) :- hit(C,ID,(Col,Row),V), allow(C,ID,(Col,Row'),V).

% Link hit/4 predicates to variable assignments
&sum{V} = X :- hit(C,ID,(Col,Row),V), column(C,ID,Col,X).
_theory_constraint((C,ID,(Col,Row)),X,"!=",V) :- allow(C,ID,(Col,Row),V), column(C,ID,Col,X), _lpx_var(X), include(X), not hit(C,ID,(Col,Row),V).

hit(C,ID,(Col,Row)) :- hit(C,ID,(Col,Row),_).
not_hit(C,ID,Row)   :- allow(C,ID,(Col,Row),_), not hit(C,ID,(Col,Row)).
