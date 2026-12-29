# MiniLang – MCS2301 Group Assignment

his is our implementation of MiniLang for MCS2301 Principles of Programming Languages.
It is written in Python and uses only the standard library, so there is nothing to install or build.

## Members
- PGT Madhushika – 25440260
- RMNJK Rajapaksha – 25440299

## What is provided

## Files

- `minilang.py` – command-line entry point (`run`, `ast`, `check`)
- `minilang_kit/lexer.py` – lexer with line:column positions and `#` comments
- `minilang_kit/ast_nodes.py` – AST node classes and S-expression printing
- `minilang_kit/errors.py` – parse, type and runtime error messages
- `minilang_kit/parser.py` – recursive-descent parser
- `minilang_kit/typechecker.py` – type checker (Task 3)
- `minilang_kit/interpreter.py` – interpreter with static and dynamic scoping (Task 4)
- `run_tests.py` – test runner that also writes `results.txt`
- `tests/public/` – the five public test programs



## Commands

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic



## Running the tests

    python run_tests.py                 # every .ml file under tests/
    python run_tests.py tests/public    # one folder only



## Variant notes
d1 = 0, d2 = 9: right-associative ^, unary minus, <= and !=


## YouTube Link: 
update the link
