from langchain_core.tools import tool
import ast
import datetime
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate(node):
    """Evaluate a parsed arithmetic expression; reject anything else"""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.operand))

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left, right = _evaluate(node.left), _evaluate(node.right)

        # huge powers would hang the server
        if isinstance(node.op, ast.Pow) and (abs(left) > 1_000_000 or abs(right) > 100):
            raise ValueError("power is too large")

        return OPERATORS[type(node.op)](left, right)

    raise ValueError("only numbers and arithmetic operators are allowed")

@tool
def get_time():
    """Get the current date and time, in UTC and in Indian Standard Time"""
    utc = datetime.datetime.now(datetime.timezone.utc)
    ist = utc.astimezone(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
    return f"UTC: {utc:%Y-%m-%d %H:%M} | IST: {ist:%Y-%m-%d %H:%M}"


@tool
def calculate(expression: str):
    """Calculate math expression"""
    if len(expression) > 200:
        return "Error: expression is too long"

    try:
        return str(_evaluate(ast.parse(expression.strip(), mode="eval").body))
    except (SyntaxError, ValueError, ArithmeticError) as e:
        return f"Error: {e}"
