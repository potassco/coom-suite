datatype(X,DT) :- type(X,T), discrete(T,DT).
datatype(X,DT) :- type(X,T), numeric(T,DT).

% Generate exactly one value for each discrete attribute if it is included
% variable_declare(X,open) :- include(X), type(X,T), discrete(T,_).
% variable_choice(X,E)     :- include(X), type(X,T), discrete(T,_), convert(T,V,E).

variable_domain(X,E,variable(include_ch(X))) :- type(X,T), discrete(T,_), convert(T,_,E).
variable_domain(X,E,variable(include_ch(X))) :- type(X,T), numeric(T,_),  convert(T,_,E).

variable_declare(include_ch(X),boolDomain) :- type(X,_).
:- value(include_ch(X),val(bool,false)),    include(X).
:- value(include_ch(X),val(bool,true)), not include(X).

phase_request(float_normalize,false).

% Generate exactly one value for each (numeric) integer/float attribute if it is included and has a range specified
% TODO: Open ranges
% variable_declare(X,open)  :- include(X), type(X,T), numeric(T,_), range(T,_,_).
% variable_choice(X,E)      :- include(X), type(X,T), numeric(T,_), range(T,_,_), convert(T,V,E).

% Check ranges for numeric attributes
ensure(CHECK) :- range(TYPE,MIN,MAX),
    type(NAME,TYPE),
    include(NAME),
    CHECK = operation(conj,(LB,(UB,()))),
    LB = operation(leq,(EMIN,(VAR,()))),
    UB = operation(leq,(VAR,(EMAX,()))),
    VAR = variable(NAME),
    EMIN = val(int,MIN),
    EMAX = val(int,MAX).
