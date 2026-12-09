datatype(X,DT) :- type(X,T), discrete(T,DT).
datatype(X,DT) :- type(X,T), numeric(T,DT).

{ _discrete_choice(X,V) : domain(T,V) } = 1 :- include(X), type(X,T), discrete(T,_).
