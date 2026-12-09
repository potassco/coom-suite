% Derive whether a table row is not hit (satisfied)
hit(C,ID,(Col,Row)) :- allow(C,ID,(Col,Row),V), column(C,ID,Col,X), value(X,V).
hit(C,ID,(Col,Row)) :- allow(C,ID,(Col,Row),V), column(C,ID,Col,X), _clingcon_var(X), include(X), &sum{X} = V.

not_hit(C,ID,Row)   :- allow(C,ID,(Col,Row),_), not hit(C,ID,(Col,Row)).
