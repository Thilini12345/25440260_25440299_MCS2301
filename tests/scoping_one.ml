# Static uses the first x (10); dynamic uses the second x (20).
# expect ast: (let x 10 (fun f y (+ x y) (let x 20 (call f 1))))
# expect check: OK
# expect static: 11
# expect dynamic: 21
let x = 10 in
let fun f(y) = x + y in
let x = 20 in
f(1)