"""
The COOM parser.

Traverses the abstract syntax tree of the COOM input
in a visitor style fashion and outputs ASP facts.
"""

# flake8: noqa
# mypy: ignore-errors
import json
import sys
from typing import List, Optional

from antlr4.tree.Tree import TerminalNode
from clingo import String

try:
    from .coom_grammar.model.ModelParser import ModelParser
    from .coom_grammar.model.ModelVisitor import ModelVisitor
    from .coom_grammar.user.UserInputParser import UserInputParser
    from .coom_grammar.user.UserInputVisitor import UserInputVisitor
except ModuleNotFoundError:  # nocoverage
    print("COOM grammar files not found. Please run \n\n     ./build_grammar.sh")
    sys.exit(1)


def _prepare_value(node) -> str:
    """Render a parse tree as escaped ASP string content."""
    if isinstance(node, (ModelParser.Formula_atomContext, UserInputParser.Formula_atomContext)):
        if node.atom_true:
            return "True"
        if node.atom_false:
            return "False"
    if isinstance(node, TerminalNode):
        value = node.getText()
        if node.symbol.type in (ModelParser.NAME, UserInputParser.NAME) and value.startswith(("'", '"')):
            if value.startswith("'"):
                content = value[1:-1]
                parts = []
                i = 0
                while i < len(content):
                    if content[i] == "\\":
                        parts.append(content[i : i + 2])
                        i += 2
                    else:
                        parts.append('\\"' if content[i] == '"' else content[i])
                        i += 1
                value = '"' + "".join(parts) + '"'
            value = json.loads(value)
        if "\0" in value:
            raise ValueError("NUL characters cannot be represented in clingo strings")
        return str(String(value))[1:-1]
    return "".join(_prepare_value(child) for child in node.getChildren())


class ASPUserInputVisitor(UserInputVisitor):
    """
    Custom visitor of the COOM Parser.
    Custom visitor of the COOM User Input Parser.
    Generates a list of ASP facts as strings.
    """

    def __init__(self) -> None:
        super().__init__()
        self.context: str = ""
        self.output_asp: List[str] = []

    def visitInput_block(self, ctx: UserInputParser.Input_blockContext):
        self.context = _prepare_value(ctx.path()) + "."
        super().visitInput_block(ctx)
        self.context = ""

    def visitSet_value(self, ctx: UserInputParser.Set_valueContext):
        path = self.context + _prepare_value(ctx.path())
        value = _prepare_value(ctx.formula_atom())
        self.output_asp.append(f'user_value("root.{path}","{value}")')
        super().visitSet_value(ctx)

    def visitAdd_instance(self, ctx: UserInputParser.Add_instanceContext):
        path = self.context + _prepare_value(ctx.path())
        self.output_asp.append(f'user_include("root.{path}")')
        super().visitAdd_instance(ctx)


class ASPModelVisitor(ModelVisitor):
    """
    Custom visitor of the COOM Parser.
    Generates a list of ASP facts as strings.
    """

    def __init__(self, numeric_constants: List[str] = []) -> None:
        super().__init__()
        # self.numeric_constants = numeric_constants
        self.parent_enum: Optional[ModelParser.EnumerationContext] = None
        self.root_name: str = "product"
        self.structure_name: str = self.root_name
        self.context: str = self.root_name
        self.constraint_idx: int = 0
        self.condition_idx: int = 0
        self.row_idx: int = 0
        self.is_table: bool = False
        self.output_asp: List[str] = []

    def visitProduct(self, ctx: ModelParser.ProductContext):
        self.output_asp.append(f'structure("{self.root_name}")')
        super().visitProduct(ctx)

    def visitStructure(self, ctx: ModelParser.StructureContext):
        self.structure_name = _prepare_value(ctx.name())
        self.output_asp.append("")
        self.output_asp.append(f'structure("{self.structure_name}")')
        super().visitStructure(ctx)
        self.structure_name = self.root_name

    def visitEnumeration(self, ctx: ModelParser.EnumerationContext):
        self.parent_enum = ctx
        self.output_asp.append("")
        self.output_asp.append(f'enumeration("{_prepare_value(ctx.name())}")')
        super().visitEnumeration(ctx)
        self.parent_enum = None

    def visitBehavior(self, ctx: ModelParser.BehaviorContext):
        if ctx.name() is not None:
            self.context = _prepare_value(ctx.name())
        super().visitBehavior(ctx)
        self.context = self.root_name

    def visitFeature(self, ctx: ModelParser.FeatureContext):
        field: ModelParser.FieldContext = ctx.field()
        feature_name = _prepare_value(field.fieldName)

        if field.number_def() is not None:
            type_name = "num"
        elif field.string_def() is not None:
            return  # ignore string features
        elif field.type_ref is not None:
            type_name = _prepare_value(field.type_ref)

        if type_name == "bool":
            type_name = "Bool"

        cardinality: ModelParser.CardinalityContext = ctx.cardinality()
        c_min = 1
        c_max = 1
        if cardinality is not None:
            c_min = cardinality.min_.text.replace("x", "")
            c_max = c_min
            if cardinality.max_ is not None:
                c_max = cardinality.max_.text.replace("x", "").replace("*", "#sup")

        self.output_asp.append(f'feature("{self.structure_name}","{feature_name}","{type_name}",{c_min},{c_max})')
        if type_name == "num":
            num: ModelParser.Number_defContext = field.number_def()
            if num.fraction() is not None:
                precision = str(num.fraction().HASHES()).count("#")
                self.output_asp.append(f'precision("{self.structure_name}","{feature_name}",{precision})')
            if num.unit() is not None:
                unit = str(num.unit().NAME())
                self.output_asp.append(f'unit("{self.structure_name}","{feature_name}","{unit}")')

            # r_min = "#inf"
            # r_max = "#sup"
            # if num.min_ is not None or num.max_ is not None:
            r_min = (
                "#inf" if not num.min_ or num.min_.getText() == "-\u221e" else num.min_.getText()
            )  # negative infinity symbol
            r_max = "#sup" if not num.max_ or num.max_.getText() == "\u221e" else num.max_.getText()  # infinity symbol
            self.output_asp.append(f'range("{self.structure_name}","{feature_name}",{r_min},{r_max})')

    def visitAttribute(self, ctx: ModelParser.AttributeContext):
        # if self.parent_enum is None:
        #     raise ValueError("illegal option")
        parent_name = _prepare_value(self.parent_enum.name())
        field: ModelParser.FieldContext = ctx.field()
        if field.number_def() is not None:
            field_type = "int"
            if field.number_def().fraction() is not None:
                field_type = "float"
        else:
            field_type = "str"
        field_name = _prepare_value(field.fieldName)
        self.output_asp.append(f'attribute("{parent_name}","{field_name}","{field_type}")')
        super().visitAttribute(ctx)

    def visitOption(self, ctx: ModelParser.OptionContext):
        # if self.parent_enum is None:
        #     raise ValueError("illegal option")
        parent_name = _prepare_value(self.parent_enum.name())
        option_name = _prepare_value(ctx.name())
        self.output_asp.append(f'option("{parent_name}", "{option_name}")')

        constant: ModelParser.ConstantContext = ctx.constant()
        if constant != []:
            parent_attr: ModelParser.AttributeContext = self.parent_enum.attribute()
            for a, c in zip(parent_attr, constant):
                field: ModelParser.FieldContext = a.field()
                attr_name = _prepare_value(field.fieldName)
                if c.floating() is not None:
                    option_value = c.floating().getText()
                    if c.floating().FLOATING() is not None:
                        option_value = f'"{option_value}"'
                elif c.name() is not None:
                    option_value = f'"{_prepare_value(c.name())}"'
                else:
                    option_value = f'"{c.getText().capitalize()}"'
                self.output_asp.append(f'attribute_value("{parent_name}","{option_name}","{attr_name}",{option_value})')

    def visitConditioned(self, ctx: ModelParser.ConditionedContext):
        self.condition_idx = 0
        if ctx.interaction() is None:
            self.output_asp.append("")
            self.output_asp.append(f"behavior({self.constraint_idx})")
            self.output_asp.append(f'context({self.constraint_idx},"{self.context}")')
            super().visitConditioned(ctx)
            self.constraint_idx += 1

    def visitExplanation(self, ctx: ModelParser.ExplanationContext):
        self.output_asp.append(f"explanation({self.constraint_idx},{ctx.name().getText()})")
        return super().visitExplanation(ctx)

    def visitAssign_default(self, ctx: ModelParser.Assign_defaultContext):
        path = _prepare_value(ctx.path())
        formula = _prepare_value(ctx.formula())
        self.output_asp.append(f'default({self.constraint_idx},"{path}","{formula}")')
        super().visitAssign_default(ctx)

    def visitAssign_imply(self, ctx: ModelParser.Assign_implyContext):
        path = _prepare_value(ctx.path())
        formula = _prepare_value(ctx.formula())
        self.output_asp.append(f'imply({self.constraint_idx},"{path}","{formula}")')
        super().visitAssign_imply(ctx)

    def visitCombinations(self, ctx: ModelParser.CombinationsContext):
        for i, f in enumerate(ctx.formula()):
            self.output_asp.append(f'combinations({self.constraint_idx},{i},"{_prepare_value(f)}")')
        super().visitCombinations(ctx)
        self.row_idx = 0

    def visitCombination_row(self, ctx: ModelParser.Combination_rowContext):
        row_type = ctx.rowType.text
        for col_idx, item in enumerate(ctx.combination_item()):
            for value in item.combination_atom():
                self.output_asp.append(
                    f'{row_type}({self.constraint_idx},({col_idx},{self.row_idx}),"{_prepare_value(value)}")'
                )
        self.is_table = True
        super().visitCombination_row(ctx)
        self.is_table = False
        self.row_idx += 1

    def visitPrecondition(self, ctx: ModelParser.PreconditionContext):
        condition = _prepare_value(ctx.condition())
        condition = f'"{condition}"'
        self.output_asp.append(f"condition({self.constraint_idx},{self.condition_idx},{condition})")
        self.condition_idx += 1
        super().visitPrecondition(ctx)

    def visitRequire(self, ctx: ModelParser.RequireContext):
        condition = _prepare_value(ctx.condition())
        condition = f'"{condition}"'
        self.output_asp.append(f"require({self.constraint_idx},{condition})")
        super().visitRequire(ctx)

    def visitCondition_or(self, ctx: ModelParser.Condition_orContext):
        cond_and: ModelParser.condition_andContext = ctx.condition_and()
        for i in range(len(cond_and) - 1):
            left = _prepare_value(cond_and[i])
            right = "||".join([_prepare_value(a) for a in cond_and[i + 1 :]])
            complete = left + "||" + right
            self.output_asp.append(f'binary("{complete}","{left}","||","{right}")')
        super().visitCondition_or(ctx)

    def visitCondition_and(self, ctx: ModelParser.Condition_andContext):
        cond_not: ModelParser.condition_notContext = ctx.condition_not()
        for i in range(len(cond_not) - 1):
            left = _prepare_value(cond_not[i])
            right = "&&".join([_prepare_value(a) for a in cond_not[i + 1 :]])
            complete = left + "&&" + right
            self.output_asp.append(f'binary("{complete}","{left}","&&","{right}")')
        super().visitCondition_and(ctx)

    def visitCondition_not(self, ctx: ModelParser.Condition_notContext):
        complete = _prepare_value(ctx)
        if ctx.condition_not() is not None:
            negated = _prepare_value(ctx.condition_not())
            self.output_asp.append(f'unary("{complete}","!","{negated}")')
        elif ctx.condition() is not None:
            in_brackets = _prepare_value(ctx.condition())
            self.output_asp.append(f'unary("{complete}","()","{in_brackets}")')
        super().visitCondition_not(ctx)

    def visitCondition_compare(self, ctx: ModelParser.Condition_compareContext):
        formula: ModelParser.FormulaContext = ctx.formula()
        parts: ModelParser.Condition_partContext = ctx.condition_part()

        left = _prepare_value(formula)
        for i, p in enumerate(parts):
            # Binary atom for compare
            right = _prepare_value(p.formula())
            compare = p.compare().getText()
            complete = left + compare + right
            self.output_asp.append(f'binary("{complete}","{left}","{compare}","{right}")')
            left = right

            # # For multiple comparisons rewrite as propositional formulas connected by &&
            # right_prop = "&&".join(
            #     [f"{l.formula().getText()}{r.getText()}" for l, r in (zip(parts[i:], parts[i + 1 :]))]
            # )
            # if right_prop != "":
            #     complete_prop = complete + "&&" + right_prop
            #     self.output_asp.append(f'binary("{complete_prop}","{complete}","&&","{right_prop}")')
        super().visitCondition_compare(ctx)

    def visitOptimize(self, ctx: ModelParser.OptimizeContext):
        priority = 0
        if ctx.priority:
            priority = int(ctx.priority.text)
        self.output_asp.append(f'{ctx.op.text}({self.constraint_idx},{priority},"{_prepare_value(ctx.formula())}")')
        return super().visitOptimize(ctx)

    def visitFormula_add(self, ctx: ModelParser.Formula_addContext):
        form_sub: ModelParser.Formula_subContext = ctx.formula_sub()
        for i in range(len(form_sub) - 1):
            left = _prepare_value(form_sub[i])
            right = "+".join([_prepare_value(a) for a in form_sub[i + 1 :]])
            complete = left + "+" + right
            self.output_asp.append(f'binary("{complete}","{left}","+","{right}")')
        super().visitFormula_add(ctx)

    def visitFormula_sub(self, ctx: ModelParser.Formula_subContext):
        form_mul: ModelParser.Formula_mulContext = ctx.formula_mul()
        for i in range(len(form_mul) - 1):
            left = _prepare_value(form_mul[i])
            right = "-".join([_prepare_value(a) for a in form_mul[i + 1 :]])
            complete = left + "-" + right
            self.output_asp.append(f'binary("{complete}","{left}","-","{right}")')
        super().visitFormula_sub(ctx)

    def visitFormula_mul(self, ctx: ModelParser.Formula_mulContext):
        form_div: ModelParser.Formula_divContext = ctx.formula_div()
        for i in range(len(form_div) - 1):
            left = _prepare_value(form_div[i])
            right = "*".join([_prepare_value(a) for a in form_div[i + 1 :]])
            complete = left + "*" + right
            self.output_asp.append(f'binary("{complete}","{left}","*","{right}")')
        super().visitFormula_mul(ctx)

    def visitFormula_div(self, ctx: ModelParser.Formula_divContext):
        form_pow: ModelParser.Formula_powContext = ctx.formula_pow()
        for i in range(len(form_pow) - 1):
            left = _prepare_value(form_pow[i])
            right = "/".join([_prepare_value(a) for a in form_pow[i + 1 :]])
            complete = left + "/" + right
            self.output_asp.append(f'binary("{complete}","{left}","/","{right}")')
        super().visitFormula_div(ctx)

    def visitFormula_pow(self, ctx: ModelParser.Formula_powContext):
        form_sign: ModelParser.Formula_signContext = ctx.formula_sign()
        for i in range(len(form_sign) - 1):
            left = _prepare_value(form_sign[i])
            right = "^".join([_prepare_value(a) for a in form_sign[i + 1 :]])
            complete = left + "^" + right
            self.output_asp.append(f'binary("{complete}","{left}","^","{right}")')
        super().visitFormula_pow(ctx)

    def visitFormula_sign(self, ctx: ModelParser.Formula_signContext):
        complete = _prepare_value(ctx)
        if ctx.formula_sign() is not None:
            if ctx.neg is not None:
                negated = _prepare_value(ctx.formula_sign())
                self.output_asp.append(f'unary("{complete}","-","{negated}")')
            else:
                # Is this really necessary?
                positive = _prepare_value(ctx.formula_sign())
                self.output_asp.append(f'unary("{complete}","+","{positive}")')
        elif ctx.formula() is not None:
            in_brackets = _prepare_value(ctx.formula())
            self.output_asp.append(f'unary("{complete}","()","{in_brackets}")')
        elif ctx.formula_func() is not None:
            func = ctx.formula_func().FUNCTION()
            for f in ctx.formula_func().formula():
                if str(func) in ["sum", "count", "min", "max", "avg"]:
                    self.output_asp.append(f'function("{self.context}","{complete}","{func}","{_prepare_value(f)}")')
                else:
                    self.output_asp.append(f'unary("{complete}","{func}","{_prepare_value(f)}")')
        super().visitFormula_sign(ctx)

    def visitPath(self, ctx: ModelParser.PathContext):
        # Only do this for actual paths? Not formulas
        if not self.is_table:
            full_path = _prepare_value(ctx)

            if full_path[0].isupper():
                self.output_asp.append(f'constant("{full_path}","str")')
            else:
                for i, p in enumerate(ctx.path_item()):
                    p = _prepare_value(p)
                    self.output_asp.append(f'path("{full_path}",{i},"{p}")')

    def visitFormula_atom(self, ctx: ModelParser.Formula_atomContext):
        if not self.is_table:
            if ctx.atom_true:
                self.output_asp.append('constant("True","str")')
            elif ctx.atom_false:
                self.output_asp.append('constant("False","str")')
            elif ctx.atom_num:
                num_ctx: ModelParser.FloatingContext = ctx.atom_num
                if num_ctx.FLOATING() is not None:
                    self.output_asp.append(f'constant("{num_ctx.FLOATING()}","float")')
                elif num_ctx.INTEGER() is not None:
                    self.output_asp.append(f'constant("{num_ctx.INTEGER()}","int")')
        return super().visitFormula_atom(ctx)
