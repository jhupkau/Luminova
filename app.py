import ast
import math
import operator

from flask import Flask, jsonify, render_template, request


app = Flask(__name__)


class CalculationError(ValueError):
    """Raised when an expression cannot be calculated safely."""


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate_node(node):
    if isinstance(node, ast.Expression):
        return _evaluate_node(node.body)

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)

        if isinstance(node.op, ast.Div) and right == 0:
            raise ZeroDivisionError

        return OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPERATORS:
        return UNARY_OPERATORS[type(node.op)](_evaluate_node(node.operand))

    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise CalculationError("Only numeric values are allowed.")

        return node.value

    raise CalculationError("Unsupported expression.")


def calculate_expression(expression):
    expression = expression.strip()

    if not expression:
        raise CalculationError("Enter an expression to calculate.")

    if len(expression) > 200:
        raise CalculationError("Expression is too long.")

    try:
        tree = ast.parse(expression, mode="eval")
        result = _evaluate_node(tree)
    except ZeroDivisionError as exc:
        raise CalculationError("Division by zero is not allowed.") from exc
    except SyntaxError as exc:
        raise CalculationError("Invalid syntax.") from exc

    if not isinstance(result, (int, float)) or not math.isfinite(result):
        raise CalculationError("Result is not a finite number.")

    return int(result) if isinstance(result, float) and result.is_integer() else result


@app.route("/")
def index():
    return render_template("index.html")


@app.post("/calculate")
def calculate():
    payload = request.get_json(silent=True) or {}
    expression = payload.get("expression", "")

    if not isinstance(expression, str):
        return jsonify({"error": "Expression must be a string."}), 400

    try:
        result = calculate_expression(expression)
    except CalculationError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)
