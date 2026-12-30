"""Type checker for MiniLang (Task 3) - TO BE WRITTEN.
 
Follow your attribute grammar: the environment `env` is the inherited
attribute (variable name -> type) and the returned type is the synthesised
attribute. Raise TypeCheckError(message) for type errors.
"""
from .ast_nodes import Node, Num, Bool, Var, BinOp, Neg, Call, Not, Let, If, FunDef
from .errors import TypeCheckError  # noqa: F401  (you will need it)
 
INT, BOOL, FUN = "int", "bool", "int -> int"
 
 
def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT
 
    if isinstance(node, Bool):
        return BOOL
 
    if isinstance(node, Neg):
        inner = type_of(node.expr, env)
        if inner == INT:
            return INT
        raise TypeCheckError("Unary minus requires an integer")
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable {node.name}")
        return env[node.name]
    if isinstance(node, Let):
        value_type = type_of(node.value, env)
        new_env = dict(env)
        new_env[node.name] = value_type
        return type_of(node.body, new_env)
 
    if isinstance(node, If):
        cond_type = type_of(node.cond, env)
 
        if cond_type != BOOL:
            raise TypeCheckError("If condition must be a boolean")
 
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
 
        if then_type != else_type:
            raise TypeCheckError("If branches must have the same type")
 
        return then_type
 
    if isinstance(node, FunDef):
        body_env = dict(env)
        body_env[node.param] = INT
 
        body_type = type_of(node.body, body_env)
 
        if body_type != INT:
            raise TypeCheckError("Function body must return an integer")
 
        rest_env = dict(env)
        rest_env[node.name] = FUN
 
        return type_of(node.rest, rest_env)
 
    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function {node.name}")
 
        if env[node.name] != FUN:
            raise TypeCheckError(f"{node.name} is not a function")
 
        arg_type = type_of(node.arg, env)
 
        if arg_type != INT:
            raise TypeCheckError("Function argument must be an integer")
 
        return INT
    if isinstance(node, Not):
        inner = type_of(node.expr, env)
        if inner != BOOL:
            raise TypeCheckError("not requires a boolean")
        return BOOL
    if isinstance(node, BinOp):
        left = type_of(node.left, env)
        right = type_of(node.right, env)
 
        if node.op in ("+", "-", "*", "/", "^"):
            if left != INT or right != INT:
                raise TypeCheckError("Arithmetic operations require integers")
            return INT
        if node.op in ("<", "=="):
            if left != INT or right != INT:
                raise TypeCheckError("Comparison operators require integers")
            return BOOL
 
        if node.op in ("and", "or"):
            if left != BOOL or right != BOOL:
                raise TypeCheckError("Boolean operators require booleans")
            return BOOL
           
 
        if node.op == "<=":
            if left != INT or right != INT:
                raise TypeCheckError("Comparison requires integers")
            return BOOL
 
        if node.op == "!=":
            if left != right or left not in (INT, BOOL):
                raise TypeCheckError("Inequality requires matching integer or boolean types")
            return BOOL
 
    raise TypeCheckError("unsupported expression")
 
def check(node: Node) -> str:
    return type_of(node, {})