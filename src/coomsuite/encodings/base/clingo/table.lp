% Derive whether a table row is not hit (satisfied)
not_hit(C,ID,Row) :- allow(C,ID,(Col,Row),_), column(C,ID,Col,X), not value(X,V) : allow(C,ID,(Col,Row),V).
