# MiniLang – MCS2301 Group Assignment

This project is our group implementation of **MiniLang** for the **MCS2301 Principles of Programming Languages** module. The interpreter is developed using **Python** and uses only the standard library.

## Members

- PGT Madhushika – 25440260
- RMNJK Rajapaksha – 25440299

## Project Description

MiniLang is a small programming language developed to demonstrate the main concepts of programming language implementation. Our project includes a lexer, parser, abstract syntax tree (AST), type checker and interpreter.

The interpreter supports both static and dynamic scoping, allowing us to understand how variable values are resolved in different execution environments.

## Implemented Features

The following features are included in our implementation:

- Integer and Boolean values
- Arithmetic operations such as addition, subtraction, multiplication, division and power
- Unary minus and Boolean NOT
- Comparison operators, including `<`, `<=`, `==` and `!=`
- Boolean operators (`and`, `or`)
- Variable declarations using `let`
- Conditional expressions using `if`
- Function definitions and function calls
- Static and dynamic scoping
- Syntax, type and runtime error handling

## Files

- `minilang.py` – Command-line entry point for running the interpreter.
- `minilang_kit/lexer.py` – Reads the source code and identifies tokens.
- `minilang_kit/ast_nodes.py` – Defines AST node classes and prints AST structures.
- `minilang_kit/errors.py` – Handles parsing, type and runtime errors.
- `minilang_kit/parser.py` – Parses MiniLang programs using recursive descent.
- `minilang_kit/typechecker.py` – Checks the types of expressions.
- `minilang_kit/interpreter.py` – Evaluates MiniLang programs using static and dynamic scoping.
- `run_tests.py` – Runs the test programs and generates `results.txt`.
- `tests/` – Contains our test programs, including successful programs and error-handling tests.

## How to Run the Project

Python is required to run the interpreter.

Open a terminal in the project directory and use the following commands.

| Task | Command |
|------|---------|
| Display the Abstract Syntax Tree | `python minilang.py ast tests/scoping_one.ml` |
| Check the program types | `python minilang.py check tests/scoping_one.ml` |
| Run using static scoping | `python minilang.py run tests/scoping_one.ml --scope=static` |
| Run using dynamic scoping | `python minilang.py run tests/scoping_one.ml --scope=dynamic` |

```bash
python minilang.py ast tests/scoping_one.ml
python minilang.py check tests/scoping_one.ml
python minilang.py run tests/scoping_one.ml --scope=static
python minilang.py run tests/scoping_one.ml --scope=dynamic
```

> Replace `FILE` with the path to a MiniLang source file.

## Scoping Modes

Our interpreter supports two scoping methods:

- **Static scoping:** A function uses the variable environment from where the function was **defined**.
- **Dynamic scoping:** A function uses the variable environment from where the function is **called**.

We created separate test programs to demonstrate the difference between these two scoping methods.

## Testing

We created our own test programs to check different parts of the implementation, including:

- Arithmetic and Boolean operations
- Variable declarations and conditional expressions
- Function definitions and function calls
- Static and dynamic scoping
- Unary minus and power operations
- Type errors
- Parsing errors
- Runtime errors

To run all available tests:

```bash
python run_tests.py
```

To run only the public tests:

```bash
python run_tests.py tests/public
```

The test runner also generates a `results.txt` file containing the test results.

**Latest test result:** ✅ 41/41 tests passed.

## Variant Notes

Our assigned variant values are:

- `d1 = 0`
- `d2 = 9`

These variants are used for the required language features, including:

- Right-associative power
- Unary minus
- `<=`
- `!=`

## YouTube Demonstration

The video demonstrates our MiniLang implementation, including the main features, execution examples, scoping behaviour and testing.

**YouTube Link:** [Paste your YouTube video link here]
