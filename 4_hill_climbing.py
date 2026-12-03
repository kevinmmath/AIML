f = eval("lambda x: " + input("f(x)= "))
x = float(input("start= "))
s = 0.01

for _ in range(1000):
    if f(x + s) > f(x) and f(x + s) >= f(x - s):
        x += s
    elif f(x - s) > f(x):
        x -= s
    else:
        break

print("Max at x =", round(x, 4), "f(x) =", round(f(x), 4))