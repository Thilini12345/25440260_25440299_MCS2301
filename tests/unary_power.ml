# Unary minus binds looser than ^
# expect ast: (neg (^ 3 2))
# expect check: OK
# expect static: -9
# expect dynamic: -9
- 3 ^ 2