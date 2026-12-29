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

You may extend or replace any of these files.

## Commands

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

Until you implement a part, the command prints `NOT IMPLEMENTED: ...`.

## Writing test programs

Put the expected output in comments at the top of each `.ml` file, one line per command:

    # expect ast: (+ 1 (* 2 3))
    # expect check: OK
    # expect static: 7
    # expect dynamic: 7
    1 + 2 * 3

Keys are `ast`, `check`, `static` and `dynamic`. For errors, the expected text only has to be the start of the output, so `# expect check: TYPE ERROR` accepts any type-error message, and `# expect ast: PARSE ERROR at 3:11` accepts any wording of the expected token. Comment lines count when line numbers are reported.

## Running the tests

    python run_tests.py                 # every .ml file under tests/
    python run_tests.py tests/public    # one folder only

The runner prints PASS or FAIL for each expectation and writes every command and its actual output to `results.txt`, which you submit in your repository.

## Variant notes

Your group implements two extra constructs (A from d1, B from d2; see the assignment sheet). The lexer already produces the tokens for every variant (`%`, `<=`, `!=`, `,` and `-`). The words `xor` and `max` come out as `IDENT` tokens; add the one you need to `VARIANT_KEYWORDS` in `lexer.py` if you want it treated as a keyword. `Neg` and `Max` nodes are provided for variants 0/5 and 2/7; the other variants use `BinOp`.
