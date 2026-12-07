"""The graph function syntax the app draws, checked the way the app reads it.

Mirrors MathExpression in the Flutter app (lib/core/widgets/math_figure.dart):
numbers, x, pi, e, + - * / ^ ( ), implicit multiplication (2x, 3sin(x)) and
the functions below, always with brackets. Anything the app would reject is
an error here, so a lesson never ships a graph that draws nothing.

ln, lg, exp, e, arcsin, arccos and arctan need app 1.0.8 or later; 1.0.7
draws the others. There is no arcctg: write pi/2 - arctan(x).
"""
from __future__ import annotations

import math
import re

FUNCTIONS = {"sqrt", "abs", "sin", "cos", "tan", "ln", "lg", "exp", "arcsin", "arccos", "arctan"}
NEEDS_1_0_8 = {"ln", "lg", "exp", "e", "arcsin", "arccos", "arctan"}
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "pos": 3, "^": 4}


def tokens(source: str) -> list:
    s = source.replace(" ", "").lower()
    out: list = []

    def implicit():
        if out and (isinstance(out[-1], float) or out[-1] in {"x", ")"}):
            out.append("*")

    i = 0
    while i < len(s):
        c = s[i]
        if re.match(r"[0-9.]", c):
            m = re.compile(r"[0-9]*\.?[0-9]+").match(s, i)
            if not m:
                raise ValueError("bad number")
            implicit()
            out.append(float(m[0]))
            i = m.end()
        elif re.match(r"[a-z]", c):
            word = re.compile(r"[a-z]+").match(s, i)[0]
            if word in FUNCTIONS:
                implicit()
                out.append(word)
                i += len(word)
            elif c == "x":
                implicit()
                out.append("x")
                i += 1
            elif word.startswith("pi"):
                implicit()
                out.append(math.pi)
                i += 2
            elif c == "e":
                implicit()
                out.append(math.e)
                i += 1
            else:
                raise ValueError(f"unknown name {word!r}")
        elif c in "+-*/^()":
            if c == "(":
                implicit()
            unary = c in "+-" and (not out or (isinstance(out[-1], str) and out[-1] in "+-*/^(" and out[-1] != ")"))
            out.append(("neg" if c == "-" else "pos") if unary else c)
            i += 1
        else:
            raise ValueError(f"bad character {c!r}")
    return out


def rpn(items: list) -> list:
    out, stack = [], []
    for t in items:
        if isinstance(t, float) or t == "x":
            out.append(t)
        elif t in FUNCTIONS:
            stack.append(t)
        elif t == "(":
            stack.append("(")
        elif t == ")":
            while stack and stack[-1] != "(":
                out.append(stack.pop())
            if not stack:
                raise ValueError("unbalanced brackets")
            stack.pop()
            if stack and stack[-1] in FUNCTIONS:
                out.append(stack.pop())
        else:
            if t in {"neg", "pos"}:
                stack.append(t)
                continue
            p, right = PRECEDENCE[t], t == "^"
            while stack and stack[-1] != "(" and stack[-1] not in FUNCTIONS:
                q = PRECEDENCE[stack[-1]]
                if q > p or (q == p and not right):
                    out.append(stack.pop())
                else:
                    break
            stack.append(t)
    while stack:
        op = stack.pop()
        if op == "(":
            raise ValueError("unbalanced brackets")
        out.append(op)
    depth = 0
    for t in out:
        if isinstance(t, float) or t == "x":
            depth += 1
        elif t in FUNCTIONS or t in {"neg", "pos"}:
            if depth < 1:
                raise ValueError("missing operand")
        else:
            if depth < 2:
                raise ValueError("missing operand")
            depth -= 1
    if depth != 1:
        raise ValueError("malformed expression")
    return out


def check(source: str) -> list[str]:
    """Problems with a graph function, as the app would see it ([] if none)."""
    if not isinstance(source, str) or not source.strip():
        return ["empty function"]
    try:
        items = tokens(source)
        rpn(items)
    except (ValueError, KeyError, TypeError) as error:
        return [f"the app cannot draw {source!r}: {error}"]
    return []
