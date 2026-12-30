# Static uses limit=10; dynamic uses limit=5.
# expect ast: (let limit 10 (fun check x (if (<= x limit) 100 200) (let limit 5 (call check 7))))
# expect check: OK
# expect static: 100
# expect dynamic: 200
let limit = 10 in
let fun check(x) = if x <= limit then 100 else 200 in
let limit = 5 in
check(7)