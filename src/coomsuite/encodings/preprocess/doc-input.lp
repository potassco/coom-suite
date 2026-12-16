%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%% Input predicates
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%*! coom_structure(N)

Declares a structure.

Args:
    - N: The name of the structure
*%

%*! coom_enumeration(N)

Declares an enumeration.

Args:
    - N: The name of the enumeration
*%

%*! coom_feature(Ctx,F,T,Min,Max)

Declares a feature of a structure or enumeration type.

Args:
    - Ctx: The context of the feature, i.e. the type that contains the feature
    - F: The name of the feature
    - T: The type of the feature (a structure, enumeration, or `"num"` for numeric)
    - Min: The minimum cardinality
    - Max: The maximum cardinality (`#sup` for unbounded)
*%

%*! coom_option(T,V)

Declares an option (domain element) of an enumeration type.

Args:
    - T: The enumeration type
    - V: The value
*%

%*! coom_attribute(T,A,Kind)

Declares an attribute of an enumeration type.
Each attribute has a discrete domain consisting of the values assigned to its enumeration's options.

Args:
    - T: The enumeration type of the attribute
    - A: The name of the attribute
    - Kind: The value type (`"str"` for string/enumeration, `"int"` for integer, or `"float"` for floating-point)
*%

%*! coom_attribute_value(T,O,A,V)

Declares the value of an attribute for a specific option of an enumeration type.

Args:
    - T: The enumeration type
    - O: The option of the enumeration
    - A: The name of the attribute
    - V: The value of the attribute for this option (a string, an integer, or a quoted floating-point literal)
*%

%*! coom_range(Ctx,N,Min,Max)

Declares the range of a numeric feature.

Args:
    - Ctx: The context of the feature, i.e. the type that contains the feature
    - N: The name of the numeric feature
    - Min: The minimum value of the range (`#inf` for unbounded)
    - Max: The maximum value of the range (`#sup` for unbounded)
*%

%*! coom_precision(Ctx,N,P)

Declares the decimal precision of a numeric feature. Its presence identifies the feature as floating-point;
without it, the feature is treated as an integer.

Args:
    - Ctx: The context of the feature, i.e. the type that contains the feature
    - N: The name of the numeric feature
    - P: The number of decimal places
*%

%*! coom_context(C,Ctx)

Declares the context of a constraint/behavior.

Args:
    - C: The constraint identifier
    - Ctx: The context of the constraint, i.e. the type the constraint applies to
*%

%*! coom_require(C,E)

Declares a require constraint.

Args:
    - C: The constraint identifier
    - E: The expression identifier
*%

%*! coom_condition(C,I,E)

Declares a condition of a constraint.

Args:
    - C: The constraint identifier
    - I: The index of the condition
    - E: The expression identifier of the condition
*%

%*! coom_binary(E,L,Op,R)

Declares a binary expression.

Args:
    - E: The expression identifier
    - L: The identifier of the left subexpression
    - Op: The binary operator
    - R: The identifier of the right subexpression
*%

%*! coom_unary(E,Op,E')

Declares a unary expression.

Args:
    - E: The expression identifier
    - Op: The unary operator
    - E': The identifier of the subexpression
*%

%*! coom_path(P,I,N)

Declares the `I`th step of a path expression.

Args:
    - P: The path identifier
    - I: The step index
    - N: The feature name at this step
*%

%*! coom_constant(C,Kind)

Declares a typed constant used in an expression.

Args:
    - C: The constant's string representation (used as its expression identifier)
    - Kind: The value type (`"str"`, `"int"`, or `"float"`); Boolean constants use `"str"`
*%

%*! coom_combinations(C,Col,P)

Defines a column of a combinations table.

Args:
    - C: The table constraint identifier
    - Col: The column index
    - P: The path defining the column
*%

%*! coom_allow(C,XY,V)

Declares an allowed value entry of a combinations table.

Args:
    - C: The table constraint identifier
    - XY: A `(Col,Row)` tuple identifying the column and row of the entry
    - V: The allowed value at that position
*%

%*! coom_function(Ctx,F,T,P)

Declares a function expression.

Args:
    - Ctx: The context of the function, i.e. the type that contains the function
    - F: The function identifier
    - T: The function type
    - P: The path expression that the function is applied to
*%

%*! coom_imply(C,P,E)

Declares an assignment constraint.

Args:
    - C: The constraint identifier
    - P: The path that gets assigned the value
    - E: The expression whose value is assigned
*%

%*! coom_minimize(C,V,E)

Declares a minimization statement.

Args:
    - C: The constraint identifier
    - V: The optimization priority
    - E: The expression to minimize
*%

%*! coom_maximize(C,V,E)

Declares a maximization statement.

Args:
    - C: The constraint identifier
    - V: The optimization priority
    - E: The expression to maximize
*%

%*! coom_default(ID,P,E)

Declares a default value.

Args:
    - ID: The constraint identifier
    - P: The variable that gets assigned a default
    - E: The expression of the default value
*%

%*! coom_explanation(C,E)

Declares an explanation for a constraint.

Args:
    - C: The constraint identifier
    - E: The explanation string
*%

%*! coom_user_include(X)

Declares a user requirement to include a specific object.

Args:
    - X: The object to include (given by its path expression)
*%

%*! coom_user_value(X,V)

Declares a user requirement to assign a specific value to a variable.

Args:
    - X: The variable identifier (path expression)
    - V: The assigned value
*%
