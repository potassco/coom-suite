%%% Determine context of an expression

% Base case: expressions at the top level of a behavior
top_expression(C,E) :- coom_require(C,E).
top_expression(C,E) :- coom_condition(C,_,E).
top_expression(C,E) :- coom_imply(C,_,E).
top_expression(C,E) :- coom_imply(C,E,_).
top_expression(C,E) :- coom_default(C,_,E).
top_expression(C,E) :- coom_default(C,E,_).
top_expression(C,E) :- coom_minimize(C,_,E).
top_expression(C,E) :- coom_maximize(C,_,E).

expression_context(E,Ctx) :- top_expression(C,E), coom_context(C,Ctx).

% Extend recursively to subexpressions of an expression
expression_context(L,Ctx)  :- coom_binary(E,L,_,_), expression_context(E,Ctx).
expression_context(R,Ctx)  :- coom_binary(E,_,_,R), expression_context(E,Ctx).
expression_context(E',Ctx) :- coom_unary(E,_,E'), expression_context(E,Ctx).


%%% Instantiate expressions (binaries, unaries and functions)

% Instantiate binaries
binary_context(X,E,L,Op,R) :- coom_binary(E,L,Op,R), expression_context(E,C), type_aux(X,C).
binary_lhs(X,E,XL)     :- binary_context(X,E,L,_,_), path_to(X,L,XL).
binary_rhs(X,E,XR)     :- binary_context(X,E,_,_,R), path_to(X,R,XR).

binary(X,E,@fmt_binary(XL,Op,XR),XL,Op,XR) :-
    binary_context(X,E,_,Op,_),
    binary_lhs(X,E,XL),
    binary_rhs(X,E,XR).

% Instantiate unaries
unary_context(X,E,Op,E') :- coom_unary(E,Op,E'), expression_context(E,C), type_aux(X,C).

unary(X,E,@fmt_unary(X',Op),Op,X') :-
    unary_context(X,E,Op,E'),
    path_to(X,E',X').

% Instantiate functions
function(X,E,T,P) :- coom_function(C,E,T,P), type_aux(X,C).

%%% Instantiate "ground" expressions
ground_expression(X,E,G) :- binary(X,E,G,_,_,_).
ground_expression(X,E,G) :- unary(X,E,G,_,_).

% Instantiate ground expressions using default arithmetic
% I.e. if one side of an arithmetic expression is undefined it is ignored
% TODO: Does this always give desired behavior?
ground_expression(X,E,XL) :- binary_context(X,E,_,"+",_), binary_lhs(X,E,XL), not binary_rhs(X,E,_).

ground_expression(X,E,XR) :- binary_context(X,E,_,"+",_), not binary_lhs(X,E,_), binary_rhs(X,E,XR).
% TODO: Extend to -,*,/,...
