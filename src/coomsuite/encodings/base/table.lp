% A table constraint is defined if none of its columns are undefined
undefined(C,ID) :- column(C,ID,_,X), not include(X).
defined(C,ID)   :- column(C,ID,_,_), not undefined(C,ID).

% Derive table specific values
allow(C,ID,(Col,Row),V) :- allow(Idx,(Col,Row),V), column(C,ID,Col,X), C=(Idx,_).

% A row of a table is not satisfied if any of its entries is not satisfied.
% Note that a table entry can contain multiple values.

% A table constraint is satisfied if one of its rows is satisfied (not not satisfied)
satisfied(C,ID) :- allow(Idx,(_,Row),_), column(C,ID,_,_), C=(Idx,_), not not_hit(C,ID,Row).
