"""Interpreter for MiniLang (Task 4).
 
scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.
 
Integer division rounds toward zero.
A negative exponent in ^ is a run-time error.
"""
 
from .ast_nodes import Node, Num, Bool, Var, BinOp, Neg, Call, Not, Let, If, FunDef
from .errors import RuntimeErrorML
 
 
def evaluate(node: Node, env: dict, scope: str):
 
    if isinstance(node, Num):
        return node.value
 
    if isinstance(node, Bool):
        return node.value
 
    if isinstance(node, Neg):
        return -evaluate(node.expr, env, scope)
 
    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)
 
    if isinstance(node, Var):
        return env[node.name]
 
    if isinstance(node, Let):
        new_env = dict(env)
        new_env[node.name] = evaluate(node.value, env, scope)
        return evaluate(node.body, new_env, scope)
 
    if isinstance(node, If):
        if evaluate(node.cond, env, scope):
            return evaluate(node.then_branch, env, scope)
        return evaluate(node.else_branch, env, scope)
    if isinstance(node, FunDef):
        new_env = dict(env)
        new_env[node.name] = (node.param, node.body, env)
        return evaluate(node.rest, new_env, scope)
    if isinstance(node, Call):
        param, body, def_env = env[node.name]
        arg = evaluate(node.arg, env, scope)
 
        if scope == "static":
            call_env = dict(def_env)
        else:
            call_env = dict(env)
 
        call_env[param] = arg
        return evaluate(body, call_env, scope)
    if isinstance(node, BinOp):
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)
        if node.op in ("+", "-", "*", "/", "^", "<", "<="):
            if type(left) is not int or type(right) is not int:
                raise RuntimeErrorML("Operators require integer operands")
        if node.op == "+":
            return left + right
 
        if node.op == "-":
            return left - right
 
        if node.op == "*":
            return left * right
 
        if node.op == "/":
            if right == 0:
                raise RuntimeErrorML("division by zero")
 
            result = abs(left) // abs(right)
 
            if (left < 0) != (right < 0):
                result = -result
 
            return result
 
        if node.op == "^":
            if right < 0:
                raise RuntimeErrorML("negative exponent")
 
            return left ** right
 
        if node.op == "<":
            return left < right
 
        if node.op == "==":
            return left == right
 
        if node.op == "<=":
            return left <= right
 
        if node.op == "!=":
            return left != right
 
        if node.op == "and":
            return left and right
 
        if node.op == "or":
            return left or right
 
    raise RuntimeErrorML("unsupported expression")
 
 
def format_value(value) -> str:
    """Print values as required: 7, true or false."""
 
    if isinstance(value, bool):
        return "true" if value else "false"
 
    return str(value)