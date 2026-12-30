# Cannot add a boolean and an integer
# expect ast: (+ true 5)
# expect check: TYPE ERROR
true + 5