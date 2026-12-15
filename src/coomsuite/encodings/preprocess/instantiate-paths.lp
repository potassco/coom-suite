%%% Determie object against which paths are evaluated

path_start(X,P)  :- coom_binary(F,P,_,_),     coom_path(P,0,_), type_aux(X,Ctx), formula_context(F,Ctx).
path_start(X,P)  :- coom_binary(F,_,_,P),     coom_path(P,0,_), type_aux(X,Ctx), formula_context(F,Ctx).
path_start(X,P)  :- coom_unary(F,_,P),        coom_path(P,0,_), type_aux(X,Ctx), formula_context(F,Ctx).
path_start(X,P)  :- coom_combinations(C,_,P), coom_path(P,0,_), type_aux(X,Ctx), coom_context(C,Ctx).
path_start(X,P)  :- coom_function(Ctx,_,_,P), coom_path(P,0,_), type_aux(X,Ctx).
path_start(X,P)  :- coom_imply(C,P,_),        coom_path(P,0,_), type_aux(X,Ctx), coom_context(C,Ctx).
path_start(X,P)  :- coom_default(C,P,_),      coom_path(P,0,_), type_aux(X,Ctx), coom_context(C,Ctx).
path_start(X,P)  :- coom_minimize(C,_,P),     coom_path(P,0,_), type_aux(X,Ctx), coom_context(C,Ctx).
path_start(X,P)  :- coom_maximize(C,_,P),     coom_path(P,0,_), type_aux(X,Ctx), coom_context(C,Ctx).

%%% Determine all "ground" paths

% Initialize normal paths
path_to(X,P,0,X') :-
    coom_path(P,0,N),
    path_start(X,P),
    child(X,N,X').

% Initialize paths starting with "root"
path_to(X,P,1,X') :-
    coom_path(P,0,"root"),
    coom_path(P,1,N),
    path_start(X,P),
    child((),N,X').

% Recursively follow path
path_to(X,P,I,X'') :-
    coom_path(P,I,N),
    path_to(X,P,I-1,X'),
    child(X',N,X'').

%%% Determine all complete paths

% Get objects to which a path is pointing to when the path ends
path_to(X,P,PX) :-
    path_to(X,P,I,X'),
    not coom_path(P,I+1,_),
    obj_path(X',PX).

% Auxiliary paths for constants and numbers
path_to(X,P,P)             :- coom_binary(F,_,_,P), coom_constant(P,"str"), formula_context(F,T), type_aux(X,T).
path_to(X,P,P)             :- coom_binary(F,P,_,_), coom_constant(P,"str"), formula_context(F,T), type_aux(X,T).
path_to(X,P,@num_const(P)) :- coom_binary(F,_,_,P), coom_constant(P,("int";"float")), formula_context(F,T), type_aux(X,T).
path_to(X,P,@num_const(P)) :- coom_binary(F,P,_,_), coom_constant(P,("int";"float")), formula_context(F,T), type_aux(X,T).

% Auxiliary paths for formulas and functions
path_to(X,F,G)                     :- ground_formula(X,F,G).
path_to(X,F,@fmt_aggregate(T,X,P)) :- function(X,F,T,P).

% Auxiliary paths for cardinalities
path_to(X,N,PX) :- coom_feature(Ctx,N,_,_,_), type_aux(X,Ctx), child(X,N,X'), obj_path(X',PX).
path_to(X,A,PX) :- coom_attribute(T,A,_),     type_aux(X,T),   child(X,A,X'), obj_path(X',PX).


% Get datatypes of paths
% Resolve a declared child type.
child_type(T,N,U) :- coom_feature(T,N,U,_,_), U != "num".
child_type(T,N,@fmt_join(T,N)) :- coom_feature(T,N,"num",_,_).
child_type(T,N,@fmt_join(T,N)) :- coom_attribute(T,N,_).

% Resolve paths relative to their context, or from the root.
path_type_step(Ctx,P,-1,Ctx) :-
    coom_path(P,0,N), N != "root", coom_context(_,Ctx).

path_type_step(Ctx,P,0,"product") :-
    coom_path(P,0,"root"), coom_context(_,Ctx).

path_type_step(Ctx,P,I+1,U) :-
    path_type_step(Ctx,P,I,T), coom_path(P,I+1,N), child_type(T,N,U).

path_to_type(Ctx,P,T) :-
    path_type_step(Ctx,P,I,T), not coom_path(P,I+1,_).

path_to_datatype(Ctx,P,DT) :-
    path_to_type(Ctx,P,T), declared_datatype(T,DT).
