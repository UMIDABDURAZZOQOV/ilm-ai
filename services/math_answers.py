"""Exact checking of Matematika answers typed by learners.

Numbers are compared as exact rationals, so 1/2, 0,5, 0.5 and 2/4 are the
same answer, and "1 000 000" equals 1000000. Mixed numbers ("2 1/3") are
accepted. Expressions (3a + 2, 2(a+3)) are compared symbolically with SymPy
after a strict character whitelist, so learner input is never evaluated as
Python.
"""
from __future__ import annotations

import re
from fractions import Fraction

MINUS = "−–"
MAX_INPUT = 120

_INT = r"\d+"
_GROUPED = r"\d{1,3}(?: \d{3})+"
_DECIMAL = rf"(?:{_GROUPED}|{_INT})(?:\.\d+)?"


class AnswerError(ValueError):
    """The input is not a well-formed answer of the expected kind."""


def _clean(text: str) -> str:
    text = (text or "").strip()
    if len(text) > MAX_INPUT:
        raise AnswerError("too_long")
    for mark in MINUS:
        text = text.replace(mark, "-")
    text = text.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    text = re.sub(r"\s+", " ", text)
    return text.replace(":", "/").replace("÷", "/")


def parse_number(text: str, *, unit: str | None = None) -> Fraction:
    """Parse an integer, decimal (dot or comma), fraction or mixed number."""
    value = _clean(text)
    if unit:
        stripped = value[: -len(unit)].strip() if value.endswith(unit) else value
        value = stripped
    sign = 1
    if value.startswith("-"):
        sign, value = -1, value[1:].strip()
    elif value.startswith("+"):
        value = value[1:].strip()
    # Decimal comma: "0,5" or "12,75". A comma between digit groups of three
    # ("1,000") is ambiguous in Uzbek usage, so only one comma is allowed.
    if value.count(",") == 1 and "." not in value:
        value = value.replace(",", ".")
    if re.fullmatch(_DECIMAL, value):
        return sign * Fraction(value.replace(" ", ""))
    mixed = re.fullmatch(rf"({_INT}) ({_INT})/({_INT})", value)
    if mixed:
        whole, top, bottom = (int(group) for group in mixed.groups())
        if bottom == 0:
            raise AnswerError("division_by_zero")
        return sign * (whole + Fraction(top, bottom))
    simple = re.fullmatch(rf"({_DECIMAL}) ?/ ?({_DECIMAL})", value)
    if simple:
        top, bottom = (Fraction(group.replace(" ", "")) for group in simple.groups())
        if bottom == 0:
            raise AnswerError("division_by_zero")
        return sign * (top / bottom)
    raise AnswerError("not_a_number")


def numbers_equal(given: str, expected: str, *, unit: str | None = None) -> bool:
    return parse_number(given, unit=unit) == parse_number(expected, unit=unit)


_EXPR_CHARS = re.compile(r"[0-9a-z+\-*/^(). ]+")


_CYRILLIC_LOOKALIKES = str.maketrans("авекмнорстух", "abekmhopctyx")


def parse_expression(text: str, variables: list[str]):
    """Parse a school algebra expression in the given single-letter variables."""
    import sympy
    from sympy.parsing.sympy_parser import (
        convert_xor,
        implicit_multiplication_application,
        parse_expr,
        standard_transformations,
    )

    value = _clean(text).lower().replace("·", "*").replace("×", "*")
    # Many phones here type Cyrillic; "к/7" means k/7. A trailing "=" ("k:7=")
    # is how the school notebook writes it, not part of the expression.
    value = value.translate(_CYRILLIC_LOOKALIKES).rstrip(" =")
    value = re.sub(r"(\d),(\d)", r"\1.\2", value)
    if not value or not _EXPR_CHARS.fullmatch(value):
        raise AnswerError("invalid_expression")
    letters = set(re.findall(r"[a-z]", value))
    allowed = {name.lower() for name in variables}
    if not letters <= allowed or any(len(name) != 1 for name in allowed):
        raise AnswerError("unknown_symbol")
    if value.count("(") != value.count(")"):
        raise AnswerError("invalid_expression")
    symbols = {name: sympy.Symbol(name) for name in allowed}
    transformations = standard_transformations + (implicit_multiplication_application, convert_xor)
    try:
        return parse_expr(value, local_dict=symbols, global_dict={"__builtins__": {}, **_sympy_globals()},
                          transformations=transformations, evaluate=True)
    except Exception as error:  # SymPy raises many types for malformed input
        raise AnswerError("invalid_expression") from error


def _sympy_globals() -> dict:
    import sympy

    return {"Integer": sympy.Integer, "Rational": sympy.Rational, "Float": sympy.Float,
            "Symbol": sympy.Symbol, "Mul": sympy.Mul, "Add": sympy.Add, "Pow": sympy.Pow}


def expressions_equal(given: str, expected: str, variables: list[str]) -> bool:
    import sympy

    difference = parse_expression(given, variables) - parse_expression(expected, variables)
    return sympy.simplify(difference) == 0


def grade(answer: dict, response: str) -> tuple[bool, str]:
    """Grade one response against a lesson's answer spec.

    Returns (correct, reason) where reason is a feedback key:
    correct, incorrect, not_a_number, invalid_expression, unknown_symbol, too_long.
    """
    kind = answer["type"]
    try:
        if kind == "number":
            ok = any(numbers_equal(response, form, unit=answer.get("unit"))
                     for form in [answer["value"], *answer.get("accept", [])])
        elif kind == "expression":
            ok = expressions_equal(response, answer["value"], answer["variables"])
        else:
            raise ValueError(f"unknown answer type {kind}")
    except AnswerError as error:
        return False, str(error)
    return ok, "correct" if ok else "incorrect"


# --- Arithmetic the AI tutor writes -------------------------------------
# The tutor may not state numbers absent from its evidence. Mathematics needs
# new numbers (720 = 2 * 360), so a number is also accepted when it sits in an
# equality inside $...$ that is checked here, exactly, to be true. Only plain
# numbers, + - * / : ^ and brackets are evaluated; anything else (letters,
# %, inequalities) is simply not verified, so it gains nothing.

_MAX_POWER = 64
_MAX_DIGITS = 18


def _tex_to_plain(span: str) -> str | None:
    text = span
    for mark in MINUS:
        text = text.replace(mark, "-")
    for command in (r"\left", r"\right", r"\,", r"\;", r"\!", r"\ "):
        text = text.replace(command, " ")
    text = re.sub(r"\^\{?\\circ\}?|°", "", text)  # degrees: 180° − 60° = 120°
    frac = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")
    while frac.search(text):
        text = frac.sub(r"((\1)/(\2))", text)
    text = re.sub(r"\\(cdot|times)(?![A-Za-z])|[×·*]", "*", text)
    text = re.sub(r"\\div(?![A-Za-z])|[:÷]", "/", text)
    text = text.replace("{", "(").replace("}", ")")
    text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", text)  # 1 000 000
    text = re.sub(r"(?<=\d),(?=\d)", ".", text)  # 0,5
    if not re.fullmatch(r"[0-9.+\-*/^()= ]+", text):
        return None
    return text


def _evaluate(text: str) -> Fraction:
    tokens = re.findall(r"\d+(?:\.\d+)?|[-+*/^()]", text)
    if "".join(tokens) != text.replace(" ", ""):
        raise AnswerError("invalid_expression")
    position = 0

    def peek():
        return tokens[position] if position < len(tokens) else None

    def take():
        nonlocal position
        position += 1
        return tokens[position - 1]

    def atom() -> Fraction:
        token = peek()
        if token == "(":
            take()
            value = sum_()
            if take() != ")":
                raise AnswerError("invalid_expression")
            return value
        if token in {"-", "+"}:
            take()
            value = power()
            return -value if token == "-" else value
        if token is None or not token[0].isdigit() or len(token) > _MAX_DIGITS:
            raise AnswerError("invalid_expression")
        return Fraction(take())

    def power() -> Fraction:
        base = atom()
        if peek() == "^":
            take()
            exponent = power()
            if exponent.denominator != 1 or abs(exponent) > _MAX_POWER:
                raise AnswerError("invalid_expression")
            if base == 0 and exponent < 0:
                raise AnswerError("division_by_zero")
            return base ** int(exponent)
        return base

    def product() -> Fraction:
        value = power()
        while peek() in {"*", "/"} or peek() == "(":
            operator = "*" if peek() == "(" else take()
            right = power()
            if operator == "/" and right == 0:
                raise AnswerError("division_by_zero")
            value = value * right if operator == "*" else value / right
        return value

    def sum_() -> Fraction:
        value = product()
        while peek() in {"+", "-"}:
            operator = take()
            right = product()
            value = value + right if operator == "+" else value - right
        return value

    result = sum_()
    if position != len(tokens):
        raise AnswerError("invalid_expression")
    return result


_SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
# An equality chain written as plain prose: digits, operators, brackets and
# "=", for example "720 = 2 · 360" or "2⁴ · 3² · 5 = 720".
_PLAIN_CHAIN = re.compile(
    r"[0-9(⁰-⁹¹²³][0-9 .,+\-−–*/:×·÷^()⁰-⁹¹²³°]*=[0-9 .,+\-−–*/:×·÷^()=⁰-⁹¹²³°]*[0-9)⁰-⁹¹²³°]")


def equality_candidates(text: str) -> list[str]:
    """Every $...$ span, and every plain equality chain outside them."""
    text = text or ""
    found = [m[1] or m[2] for m in re.finditer(r"\$\$(.+?)\$\$|\$(.+?)\$", text, flags=re.S)]
    prose = re.sub(r"\$\$.+?\$\$|\$.+?\$", "\n", text, flags=re.S)
    # A comma or full stop followed by a space ends a clause, not a number.
    for clause in re.split(r"[,.;]\s|\n", prose):
        found += [m[0] for m in _PLAIN_CHAIN.finditer(clause)]
    return found


def checked_equality_spans(text: str) -> list[str]:
    """The equalities of `text` ($...$ or plain) that are numeric and true."""
    spans = []
    for span in equality_candidates(text):
        if len(span) > 300 or span.count("=") < 1:
            continue
        # 2⁴ is 2^4; a run of superscript digits is one exponent.
        written = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m[0].translate(_SUPERSCRIPT), span)
        plain = _tex_to_plain(written)
        if plain is None:
            continue
        sides = plain.split("=")
        try:
            values = [_evaluate(side) for side in sides]
        except (AnswerError, ZeroDivisionError, OverflowError, ValueError):
            continue
        if len(values) >= 2 and all(value == values[0] for value in values):
            spans.append(span)
    return spans
