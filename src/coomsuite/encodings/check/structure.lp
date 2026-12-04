% Always include root object
include("root").

% Generate include predicates for objects
:- include(X), not type(X,_).

% include/1 atoms are hidden for attributes
include(X) :- value(X,_), type(X,_).

% Do not include an object if its parent is not included
:- include(X), parent(X,P), not include(P).

% Indices in ascending order
:-  include(X),  set(P,X ), index(X, I), I > 0,
not include(X'), set(P,X'), index(X',I-1), constraint((P,_),_).
