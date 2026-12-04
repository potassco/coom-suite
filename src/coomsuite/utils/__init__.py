"""
Utilities.
"""

from importlib.resources import as_file, files

from antlr4 import CommonTokenStream, InputStream
from clingo import Control, Symbol
from clingo.symbol import parse_term

from coomsuite.utils.parse_coom import ASPModelVisitor, ASPUserInputVisitor

from .coom_grammar.model.ModelLexer import ModelLexer
from .coom_grammar.model.ModelParser import ModelParser
from .coom_grammar.user.UserInputLexer import UserInputLexer
from .coom_grammar.user.UserInputParser import UserInputParser


def run_antlr4_visitor(coom_input_stream: InputStream, grammar: str) -> list[str]:
    """
    Run the ANTLR4 Visitor.

    Args:
        coom_input_stream (antlr4.InputStream): The input COOM encoding as a file stream
        grammar (str): The grammar to parse, either "model" or "user"

    Returns:
        List[str]: The converted ASP instance

    """
    if grammar == "model":
        lexer = ModelLexer(coom_input_stream)
        stream = CommonTokenStream(lexer)
        parser = ModelParser(stream)
        tree = parser.root()
        visitor = ASPModelVisitor()
        visitor.visitRoot(tree)
    elif grammar == "user":
        lexer = UserInputLexer(coom_input_stream)
        stream = CommonTokenStream(lexer)
        parser = UserInputParser(stream)
        tree = parser.user_input()
        visitor = ASPUserInputVisitor()
        visitor.visitUser_input(tree)
    return visitor.output_asp


def get_encoding(file_name: str) -> str:  # nocoverage
    """
    Get the path to a given ASP encoding in the encodings folder.

    Args:
        file_name (str): The name of the ASP encoding with the extension

    Returns:
        str: The string for the path to the ASP encoding
    """
    with as_file(files("coomsuite") / "encodings" / file_name) as file:
        return str(file)


def add_facts_backend(ctl: Control, facts: list[Symbol]) -> None:
    """
    Add a list of symbols as facts via the backend.
    """
    with ctl.backend() as backend:
        for fact in facts:
            atom_fact = backend.add_atom(fact)
            backend.add_rule([atom_fact])


def get_symbols(facts: str | None = None, file_path: str | None = None) -> list[Symbol]:
    """
    Convert program containing only facts to a list of clingo Symbols.

    Input can be a string and/or a path to a file.
    """
    facts_split = []
    if facts:
        facts_split.extend(facts.split("\n"))
    if file_path:
        with open(file_path, encoding="utf-8") as f:
            facts_split.extend(list(f))
    string_facts = [fact.strip().removesuffix(".") for fact in facts_split if not fact.startswith("%")]
    return [parse_term(fact) for fact in string_facts if fact not in ["", "\n"]]


def asp2coom(s: Symbol) -> str:
    """
    Format ASP output symbols to a more readable COOM format.
    """
    if s.name == "include":
        return s.arguments[0].string.removeprefix("root.")
    if s.name == "value":
        path = s.arguments[0].string.removeprefix("root.")
        value = s.arguments[1]
        return f"{path} = {value}"
    raise ValueError(f"Unrecognized predicate: {s.name}")


def coom2asp(c: str) -> str:
    """
    Convert COOM facts to ASP facts.
    """
    if "=" in c:
        path, value = c.split("=")
        return f'value("root.{path.strip()}",{value.strip()})'
    path = c.strip()
    return f'include("root.{path}")'
