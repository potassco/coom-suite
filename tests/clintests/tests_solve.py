"""
Contains the clintest solving cases and their corresponding input file or facts.

The key of the dictionary corresponds to the name of the test.

Some tests contain a "ftest" entry which is a test modified especially to work with flingo.
All other tests work with both clingo and flingo.
"""

from typing import Any

from . import TEST_EMPTY, TEST_UNSAT, OptimalModel, StableModels

TESTS_SOLVE: dict[str, dict[str, Any]] = {
    "empty": {"test": TEST_EMPTY, "facts": []},
    "optional_part": {
        "test_factory": StableModels,
        "models": ({'include("root.a[0]")'}, set()),
        "facts": [
            'type("root","product")',
            'type("root.a[0]","A")',
            'index("root.a[0]",0)',
            'parent("root.a[0]","root")',
            'part("product")',
            'part("A")',
        ],
    },
    "mandatory_part": {
        "test_factory": StableModels,
        "models": ({'include("root.a[0]")'}),
    },
    "part_with_cardinality": {
        "test_factory": StableModels,
        "models": ({'include("root.a[0]")'}, {'include("root.a[0]")', 'include("root.a[1]")'}),
    },
    "optional_part_with_subpart": {
        "test_factory": StableModels,
        "models": (set(), {'include("root.a[0]")', 'include("root.a[0].b[0]")'}),
    },
    "simple_discrete_str": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]","A1")'}, {'value("root.a[0]","A2")'}),
    },
    "optional_discrete_str": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.a[0]","A1")'}, {'value("root.a[0]","A2")'}),
    },
    "multiple_discrete_str": {
        "test_factory": StableModels,
        "models": (
            {'value("root.a[0]","A1")', 'value("root.a[1]","A1")'},
            {'value("root.a[0]","A1")', 'value("root.a[1]","A2")'},
            {'value("root.a[0]","A2")', 'value("root.a[1]","A1")'},
            {'value("root.a[0]","A2")', 'value("root.a[1]","A2")'},
        ),
    },
    "simple_discrete_int": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",3)'}, {'value("root.a[0]",7)'}),
    },
    "optional_discrete_int": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.a[0]",3)'}, {'value("root.a[0]",7)'}),
    },
    "multiple_discrete_int": {
        "test_factory": StableModels,
        "models": (
            {'value("root.a[0]",3)', 'value("root.a[1]",3)'},
            {'value("root.a[0]",3)', 'value("root.a[1]",7)'},
            {'value("root.a[0]",7)', 'value("root.a[1]",3)'},
            {'value("root.a[0]",7)', 'value("root.a[1]",7)'},
        ),
    },
    "simple_discrete_float": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]","1.4")'}, {'value("root.a[0]","2.5")'}),
    },
    "optional_discrete_float": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.a[0]","1.4")'}, {'value("root.a[0]","2.5")'}),
    },
    "multiple_discrete_float": {
        "test_factory": StableModels,
        "models": (
            {'value("root.a[0]","1.4")', 'value("root.a[1]","1.4")'},
            {'value("root.a[0]","1.4")', 'value("root.a[1]","2.5")'},
            {'value("root.a[0]","2.5")', 'value("root.a[1]","1.4")'},
            {'value("root.a[0]","2.5")', 'value("root.a[1]","2.5")'},
        ),
    },
    "simple_numeric_int": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}, {'value("root.a[0]",2)'}),
        "numeric": True,
    },
    "optional_numeric_int": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.a[0]",1)'}, {'value("root.a[0]",2)'}),
        "numeric": True,
    },
    "multiple_numeric_int": {
        "test_factory": StableModels,
        "models": (
            {'value("root.a[0]",1)', 'value("root.a[1]",1)'},
            {'value("root.a[0]",1)', 'value("root.a[1]",2)'},
            {'value("root.a[0]",2)', 'value("root.a[1]",1)'},
            {'value("root.a[0]",2)', 'value("root.a[1]",2)'},
        ),
        "numeric": True,
    },
    "simple_numeric_float": {
        "test_factory": StableModels,
        "models": (
            {'value("root.a[0]","1.0")'},
            {'value("root.a[0]","1.1")'},
            {'value("root.a[0]","1.2")'},
            {'value("root.a[0]","1.3")'},
            {'value("root.a[0]","1.4")'},
            {'value("root.a[0]","1.5")'},
            {'value("root.a[0]","1.6")'},
            {'value("root.a[0]","1.7")'},
            {'value("root.a[0]","1.8")'},
            {'value("root.a[0]","1.9")'},
            {'value("root.a[0]","2.0")'},
        ),
        "numeric": True,
    },
    "optional_numeric_float": {
        "test_factory": StableModels,
        "models": (
            set(),
            {'value("root.a[0]","1.0")'},
            {'value("root.a[0]","1.1")'},
            {'value("root.a[0]","1.2")'},
            {'value("root.a[0]","1.3")'},
            {'value("root.a[0]","1.4")'},
            {'value("root.a[0]","1.5")'},
            {'value("root.a[0]","1.6")'},
            {'value("root.a[0]","1.7")'},
            {'value("root.a[0]","1.8")'},
            {'value("root.a[0]","1.9")'},
            {'value("root.a[0]","2.0")'},
        ),
        "numeric": True,
    },
    "unbounded_numeric_int": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}, {'value("root.a[0]",2)'}),
        "numeric": True,
    },
    "unbounded_numeric_int_below": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}, {'value("root.a[0]",2)'}),
        "numeric": True,
    },
    "unbounded_numeric_int_above": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}, {'value("root.a[0]",2)'}),
        "numeric": True,
    },
    "condition_path": {
        "test_factory": StableModels,
        "numeric": True,
        "models": (
            {'value("root.b[0]","True")', 'value("root.x[0]",2)'},
            {'value("root.b[0]","False")', 'value("root.x[0]",0)'},
            {'value("root.b[0]","False")', 'value("root.x[0]",1)'},
            {'value("root.b[0]","False")', 'value("root.x[0]",2)'},
        ),
    },
    "eq_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10=10"),"boolean")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
        ],
    },
    "neq_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10!=11"),"boolean")',
            'binary("10!=11","10","!=","11")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "le_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"9<10"),"boolean")',
            'binary("9<10","9","<","10")',
            'constant("9","int")',
            'constant("10","int")',
        ],
    },
    "leq_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10<=10"),"boolean")',
            'binary("10<=10","10","<=","10")',
            'constant("10","int")',
        ],
    },
    "ge_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"12>10"),"boolean")',
            'binary("12>10","12",">","10")',
            'constant("10","int")',
            'constant("12","int")',
        ],
    },
    "geq_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10>=8"),"boolean")',
            'binary("10>=8","10",">=","8")',
            'constant("10","int")',
            'constant("8","int")',
        ],
    },
    "eq_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10=11"),"boolean")',
            'binary("10=11","10","=","11")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "neq_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10!=10"),"boolean")',
            'binary("10!=10","10","!=","10")',
            'constant("10","int")',
        ],
    },
    "le_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10<10"),"boolean")',
            'binary("10<10","10","<","10")',
            'constant("10","int")',
        ],
    },
    "leq_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"11<=10"),"boolean")',
            'binary("11<=10","11","<=","10")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "ge_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10>10"),"boolean")',
            'binary("10>10","10",">","10")',
            'constant("10","int")',
        ],
    },
    "geq_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10>=11"),"boolean")',
            'binary("10>=11","10",">=","11")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "neg_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"!10=11"),"boolean")',
            'unary("!10=11","!","10=11")',
            'binary("10=11","10","=","11")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "par_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"(10=10)"),"boolean")',
            'unary("(10=10)","()","10=10")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
        ],
    },
    "or_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10=11||10=10"),"boolean")',
            'binary("10=11||10=10","10=11","||","10=10")',
            'binary("10=11","10","=","11")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "and_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"11=11&&10=10"),"boolean")',
            'binary("11=11&&10=10","11=11","&&","10=10")',
            'binary("11=11","11","=","11")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "par_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"(10=11)"),"boolean")',
            'unary("(10=11)","()","10=11")',
            'binary("10=11","10","=","11")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "neg_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"!10=10"),"boolean")',
            'unary("!10=10","!","10=10")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
        ],
    },
    "or_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10=11||10=9"),"boolean")',
            'binary("10=11||10=9","10=11","||","10=9")',
            'binary("10=11","10","=","11")',
            'binary("10=9","10","=","9")',
            'constant("9","int")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "and_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"10=11&&10=10"),"boolean")',
            'binary("10=11&&10=10","10=11","&&","10=10")',
            'binary("10=11","10","=","11")',
            'binary("10=10","10","=","10")',
            'constant("10","int")',
            'constant("11","int")',
        ],
    },
    "binary_undef": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"x=5"),"boolean")',
            'binary("x=5","x","=","5")',
            'constant("5","int")',
        ],
    },
    "unary_undef": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"!x"),"boolean")',
            'unary("!x","!","x")',
        ],
    },
    "table_discrete_str": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]","A1")', 'value("root.y[0]","A2")'},
            {'value("root.x[0]","A1")', 'value("root.y[0]","A3")'},
            {'value("root.x[0]","A2")', 'value("root.y[0]","A1")'},
            {'value("root.x[0]","A3")', 'value("root.y[0]","A2")'},
        ),
    },
    "table_discrete_int": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]",1)', 'value("root.y[0]",2)'},
            {'value("root.x[0]",1)', 'value("root.y[0]",3)'},
            {'value("root.x[0]",2)', 'value("root.y[0]",1)'},
            {'value("root.x[0]",3)', 'value("root.y[0]",2)'},
        ),
    },
    "table_discrete_float": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]","1.2")', 'value("root.y[0]","2.5")'},
            {'value("root.x[0]","1.2")', 'value("root.y[0]","5.7")'},
            {'value("root.x[0]","2.5")', 'value("root.y[0]","1.2")'},
            {'value("root.x[0]","5.7")', 'value("root.y[0]","2.5")'},
        ),
    },
    "table_numeric_int": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]",1)', 'value("root.y[0]",2)'},
            {'value("root.x[0]",1)', 'value("root.y[0]",3)'},
            {'value("root.x[0]",2)', 'value("root.y[0]",1)'},
            {'value("root.x[0]",3)', 'value("root.y[0]",2)'},
        ),
        "numeric": True,
    },
    "table_numeric_float": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]","1.5")', 'value("root.y[0]","2.9")'},
            {'value("root.x[0]","1.5")', 'value("root.y[0]","3.0")'},
            {'value("root.x[0]","2.9")', 'value("root.y[0]","1.5")'},
            {'value("root.x[0]","3.0")', 'value("root.y[0]","2.9")'},
        ),
        "numeric": True,
    },
    "table_mixed": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]","A1")', 'value("root.y[0]",2)'},
            {'value("root.x[0]","A1")', 'value("root.y[0]",3)'},
            {'value("root.x[0]","A2")', 'value("root.y[0]",1)'},
            {'value("root.x[0]","A3")', 'value("root.y[0]",2)'},
        ),
    },
    "table_wildcard": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]","A1")', 'value("root.y[0]","A1")'},
            {'value("root.x[0]","A2")', 'value("root.y[0]","A1")'},
            {'value("root.x[0]","A2")', 'value("root.y[0]","A2")'},
        ),
    },
    "table_undef": {
        "test_factory": StableModels,
        "models": ({'value("root.x[0]","A1")'}, {'value("root.x[0]","A2")'}),
    },
    "table_undef2": {
        "test": TEST_EMPTY,
        "facts": [
            'part("product")',
            'type("root","product")',
            'constraint((0,"root"),"table")',
            'column((0,"root"),0,0,"root.a[0]")',
        ],
    },
    "empty_table": {
        "test": TEST_UNSAT,
    },
    "plus_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"10=5+5"),"boolean")',
            'binary("10=5+5","10","=","5+5")',
            'binary("5+5","5","+","5")',
            'constant("5","int")',
            'constant("10","int")',
        ],
    },
    "minus_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"5=10-5"),"boolean")',
            'binary("5=10-5","5","=","10-5")',
            'binary("10-5","10","-","5")',
            'constant("5","int")',
            'constant("10","int")',
        ],
    },
    "mult_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"4=2*2"),"boolean")',
            'binary("4=2*2","4","=","2*2")',
            'binary("2*2","2","*","2")',
            'constant("2","int")',
            'constant("4","int")',
        ],
    },
    "unary_plus_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"+2=2"),"boolean")',
            'binary("+2=2","+2","=","2")',
            'unary("+2","+","2")',
            'constant("2","int")',
        ],
    },
    "unary_minus_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"-2=0-2"),"boolean")',
            'binary("-2=0-2","-2","=","0-2")',
            'binary("0-2","0","-","2")',
            'unary("-2","-","2")',
            'constant("0","int")',
            'constant("2","int")',
        ],
    },
    "plus_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"11=5+5"),"boolean")',
            'binary("11=5+5","11","=","5+5")',
            'binary("5+5","5","+","5")',
            'constant("5","int")',
            'constant("11","int")',
        ],
    },
    "minus_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"5=11-5"),"boolean")',
            'binary("5=11-5","5","=","11-5")',
            'binary("11-5","11","-","5")',
            'constant("5","int")',
            'constant("11","int")',
        ],
    },
    "mult_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"5=2*2"),"boolean")',
            'binary("5=2*2","5","=","2*2")',
            'binary("2*2","2","*","2")',
            'constant("2","int")',
            'constant("5","int")',
        ],
    },
    "unary_minus_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"-2=1-2"),"boolean")',
            'binary("-2=1-2","-2","=","1-2")',
            'binary("1-2","1","-","2")',
            'unary("-2","-","2")',
            'constant("1","int")',
            'constant("2","int")',
        ],
    },
    "plus_undef_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"2=2+x"),"boolean")',
            'binary("2=2+x","2","=","2+x")',
            'binary("2+x","2","+","x")',
            'constant("2","int")',
        ],
    },
    "minus_undef_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"2=2-x"),"boolean")',
            'binary("2=2-x","2","=","2-x")',
            'binary("2-x","2","-","x")',
            'constant("2","int")',
        ],
    },
    "plus_undef_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"4=2+x"),"boolean")',
            'binary("4=2+x","4","=","2+x")',
            'binary("2+x","2","+","x")',
            'constant("2","int")',
            'constant("4","int")',
        ],
    },
    "minus_undef_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"4=2-x"),"boolean")',
            'binary("4=2-x","4","=","2-x")',
            'binary("2-x","2","-","x")',
            'constant("2","int")',
            'constant("4","int")',
        ],
    },
    "optional_operand": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]",2)'},
            {'value("root.x[0]",2)', 'value("root.y[0]",0)'},
            {'value("root.x[0]",1)', 'value("root.y[0]",1)'},
            {'value("root.x[0]",2)', 'value("root.y[0]",1)'},
        ),
        "numeric": True,
    },
    "precedence_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"2*2+2=6"),"boolean")',
            'binary("2*2+2=6","2*2+2","=","6")',
            'binary("2*2+2","2*2","+","2")',
            'binary("2*2","2","*","2")',
            'constant("2","int")',
            'constant("6","int")',
        ],
    },
    "precedence_par_sat": {
        "test": TEST_EMPTY,
        "facts": [
            'constraint((0,"2*(2+2)=8"),"boolean")',
            'binary("2*(2+2)=8","2*(2+2)","=","8")',
            'binary("2*(2+2)","2","*","(2+2)")',
            'unary("(2+2)","()","2+2")',
            'binary("2+2","2","+","2")',
            'constant("2","int")',
            'constant("8","int")',
        ],
    },
    "precedence_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"2*2+2=8"),"boolean")',
            'binary("2*2+2=8","2*2+2","=","8")',
            'binary("2*2+2","2*2","+","2")',
            'binary("2*2","2","*","2")',
            'constant("2","int")',
            'constant("8","int")',
        ],
    },
    "precedence_par_unsat": {
        "test": TEST_UNSAT,
        "facts": [
            'constraint((0,"2*(2+2)=6"),"boolean")',
            'binary("2*(2+2)=6","2*(2+2)","=","6")',
            'binary("2*(2+2)","2","*","(2+2)")',
            'unary("(2+2)","()","2+2")',
            'binary("2+2","2","+","2")',
            'constant("2","int")',
            'constant("6","int")',
        ],
    },
    "count": {
        "test_factory": StableModels,
        "models": ({'include("root.x[0]")', 'include("root.x[1]")'}),
    },
    "sum": {
        "test_factory": StableModels,
        "models": ({'value("root.x[0]",1)', 'value("root.x[1]",2)'}, {'value("root.x[0]",2)', 'value("root.x[1]",1)'}),
        "numeric": True,
    },
    "min": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]",4)', 'value("root.x[1]",3)'},
            {'value("root.x[0]",3)', 'value("root.x[1]",3)'},
            {'value("root.x[0]",3)', 'value("root.x[1]",4)'},
        ),
    },
    "max": {
        "test_factory": StableModels,
        "models": ({'value("root.x[0]",3)', 'value("root.x[1]",3)'}),
    },
    "default_simple_discrete_str": {"test_factory": StableModels, "models": ({'value("root.color[0]","White")'})},
    "default_simple_discrete_int": {"test_factory": StableModels, "models": ({'value("root.size[0]",2)'})},
    "default_simple_numeric_int": {
        "test_factory": StableModels,
        "models": ({'value("root.size[0]",2)'}),
        "numeric": True,
    },
    "default_simple_numeric_float": {
        "test_factory": StableModels,
        "models": ({'value("root.size[0]","2.25")'}),
        "numeric": True,
    },
    "default_optional_discrete_str": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.color[0]","White")'}),
    },
    "default_optional_discrete_int": {"test_factory": StableModels, "models": (set(), {'value("root.size[0]",2)'})},
    "default_optional_numeric_int": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.size[0]",2)'}),
        "numeric": True,
    },
    "default_optional_numeric_float": {
        "test_factory": StableModels,
        "models": (set(), {'value("root.size[0]","2.25")'}),
        "numeric": True,
    },
    "default_simple_user": {
        "test_factory": StableModels,
        "models": ({'value("root.color[0]","Black")'}),
    },
    "default_simple_include": {
        "test_factory": StableModels,
        "models": (set(), {'include("root.bike[0]")', 'value("root.bike[0].color[0]","White")'}),
    },
    "default_expressions": {
        "test_factory": StableModels,
        "models": (
            {
                'include("root.bike[0]")',
                'value("root.a[0]",-3)',
                'value("root.bike[0].w[0]",4)',
                'value("root.c[0]",0)',
                'value("root.d[0]",1)',
            },
            {
                'include("root.bike[0]")',
                'value("root.a[0]",-3)',
                'value("root.bike[0].w[0]",4)',
                'value("root.c[0]",1)',
                'value("root.d[0]",2)',
            },
            {
                'include("root.bike[0]")',
                'value("root.a[0]",-3)',
                'value("root.bike[0].w[0]",4)',
                'value("root.c[0]",2)',
                'value("root.d[0]",3)',
            },
        ),
        "numeric": True,
    },
    "default_undefined": {
        "test_factory": StableModels,
        "models": (
            {'value("root.x[0]",0)'},
            {'value("root.x[0]",1)'},
            {'include("root.bag[0]")', 'value("root.bag[0].w[0]",0)', 'value("root.x[0]",0)'},
            {'include("root.bag[0]")', 'value("root.bag[0].w[0]",1)', 'value("root.x[0]",1)'},
        ),
        "numeric": True,
    },
    "minimize": {
        "test_factory": OptimalModel,
        "models": ({'value("root.totalWeight[0]",1)'}),
    },
    "maximize": {
        "test_factory": OptimalModel,
        "models": ({'value("root.totalOutput[0]",10)'}),
    },
    "minimize_priority": {
        "test_factory": OptimalModel,
        "models": ({'include("root.bags[0]")', 'value("root.bags[0].volume[0]",0) '}),
    },
    "maximize_priority": {
        "test_factory": OptimalModel,
        "models": ({'include("root.bags[0]")', 'value("root.bags[0].volume[0]",10)'}),
    },
    "minimize_maximize_function": {
        "test_factory": OptimalModel,
        "models": ({'include("root.bags[0]")', 'value("root.bags[0].volume[0]",10)'}),
    },
    "maximize_minimize_function": {
        "test_factory": OptimalModel,
        "models": (
            {
                'include("root.bags[0]")',
                'include("root.bags[1]")',
                'value("root.bags[0].volume[0]",10)',
                'value("root.bags[1].volume[0]",10)',
            }
        ),
    },
    "add_part": {"test_factory": StableModels, "models": ({'include("root.a[0]")'})},
    "add_attribute": {
        "test_factory": StableModels,
        "models": ({'value("root.basket[0]","White")'}, {'value("root.basket[0]","Black")'}),
    },
    "set_value_discrete_str": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]","A1")'}),
    },
    "set_value_discrete_int": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}),
    },
    "set_value_discrete_float": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]","3.14")'}),
    },
    "set_value_numeric_int": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]",1)'}),
        "numeric": True,
    },
    "set_value_numeric_float": {
        "test_factory": StableModels,
        "models": ({'value("root.a[0]","1.3")'}),
        "numeric": True,
    },
    "add_invalid_variable": {
        "test_factory": StableModels,
        "models": (set()),
        "facts": ['user_include("root.basket[0]")'],
    },
    "set_invalid_variable": {
        "test_factory": StableModels,
        "models": (set()),
        "facts": ['user_value("root.color[0]","Yellow")'],
    },
    "set_invalid_type": {
        "test_factory": StableModels,
        "models": (set(), {'include("root.basket[0]")'}),
    },
    "set_invalid_value_discrete_str": {
        "test_factory": StableModels,
        "models": ({'value("root.color[0]","Red")'}),
    },
    "set_invalid_value_discrete_int": {
        "test_factory": StableModels,
        "models": ({'value("root.size[0]",10)'}),
    },
    "set_invalid_value_numeric_int": {
        "test_factory": StableModels,
        "models": ({'value("root.size[0]",1)'}, {'value("root.size[0]",2)'}, {'value("root.size[0]",3)'}),
        "numeric": True,
    },
    "set_invalid_value_numeric_float": {
        "test_factory": StableModels,
        "models": (
            {'value("root.size[0]","1.0")'},
            {'value("root.size[0]","1.1")'},
            {'value("root.size[0]","1.2")'},
            {'value("root.size[0]","1.3")'},
            {'value("root.size[0]","1.4")'},
            {'value("root.size[0]","1.5")'},
            {'value("root.size[0]","1.6")'},
            {'value("root.size[0]","1.7")'},
            {'value("root.size[0]","1.8")'},
            {'value("root.size[0]","1.9")'},
            {'value("root.size[0]","2.0")'},
        ),
        "numeric": True,
    },
}
