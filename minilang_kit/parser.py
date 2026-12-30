"""Recursive-descent parser for MiniLang (Task 2).
 
The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""
 
from .ast_nodes import Node, Num, Bool, Var, BinOp, Neg, Call, Not, Let, If, FunDef
from .errors import ParseError
from .lexer import Token, tokenize
 
 
class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0
 
    # ---- helpers ----
 
    def peek(self) -> Token:
        return self.tokens[self.pos]
 
    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok
 
    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)
 
    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False
 
    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
               
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)
 
    # ---- grammar ----
 
    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")  # the whole input must be one expression
        return node
 
   
 
    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "if"):
            cond = self.parse_expr()
            self.expect("KEYWORD", "then")
            then_branch = self.parse_expr()
            self.expect("KEYWORD", "else")
            else_branch = self.parse_expr()
            return If(cond, then_branch, else_branch)
 
        if self.match("KEYWORD", "let"):
            if self.match("KEYWORD", "fun"):
                name = self.expect("IDENT").value
                self.expect("OP", "(")
                param = self.expect("IDENT").value
                self.expect("OP", ")")
                self.expect("OP", "=")
                body = self.parse_expr()
                self.expect("KEYWORD", "in")
                rest = self.parse_expr()
                return FunDef(name, param, body, rest)
 
            name = self.expect("IDENT").value
            self.expect("OP", "=")
            value = self.parse_expr()
            self.expect("KEYWORD", "in")
            body = self.parse_expr()
            return Let(name, value, body)
 
        return self.parse_or()
 
 
 
    def parse_or(self) -> Node:
        left = self.parse_and()
        while self.match("KEYWORD", "or"):
            left = BinOp("or", left, self.parse_and())
        return left
 
    def parse_and(self) -> Node:
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            left = BinOp("and", left, self.parse_not())
        return left
 
    def parse_not(self) -> Node:
        # Not = "not", Not | Comparison
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comparison()
 
    def parse_comparison(self) -> Node:
        # Comparison = Additive, [ ("<" | "<=" | "==" | "!=") , Additive ]
        left = self.parse_additive()
        tok = self.peek()
        for op in ("<", "<=", "==", "!="):
            if tok.kind != "EOF" and tok.value == op:
                self.advance()
                right = self.parse_additive()
                return BinOp(op, left, right)
        return left
 
    def parse_additive(self) -> Node:
        left = self.parse_term()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_term())
        return left
 
 
    def parse_term(self) -> Node:
        left = self.parse_unary()
        while self.check("OP", "*") or self.check("OP", "/"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_unary())
        return left
 
    def parse_unary(self) -> Node:
        if self.match("OP", "-"):
            return Neg(self.parse_unary())
        return self.parse_power()
 
    def parse_power(self) -> Node:
        left = self.parse_primary()
        if self.match("OP", "^"):
            return BinOp("^", left, self.parse_unary())
        return left
    def parse_primary(self) -> Node:
        if self.check("INT"):
            token = self.advance()
            return Num(int(token.value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node
        if self.check("IDENT"):
            token = self.advance()
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(token.value, arg)
            return Var(token.value)
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "expression")
def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()