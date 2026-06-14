def fib():
    a = 0
    b = 1
    while b:
        a, b = b, a+b
        yield b-a

f = fib()
print(next(f))
print(next(f))
print(next(f))
print(next(f))