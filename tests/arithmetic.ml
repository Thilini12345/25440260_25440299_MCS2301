# Negative division test
# expect ast: (/ (- 0 7) 2)
# expect check: OK
# expect static: -3
# expect dynamic: -3
(0 - 7) / 2