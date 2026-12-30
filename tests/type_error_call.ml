# Boolean passed to a function
# expect ast: (fun f n (+ n 1) (call f true))
# expect check: TYPE ERROR
let fun f(n) = n + 1 in f(true)