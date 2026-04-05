from grad_engine.value import Value

def main():
    a = Value(10, label="a")
    b = Value(20, label="b")
    print(a)
    print(b)
    c = a * b
    c.label = "c"
    e = Value(1, label="e")
    d = c + e
    d.label = "d"
    print(c)
    print(d)

    print("c", c._prev)
    print("c_op", c._op)

    print("Default Gradients")
    print("Gradient of a: ", a.grad)
    print("Gradient of b: ", b.grad)
    print("Gradient of c: ", c.grad)
    print("Gradient of d: ", d.grad)
    print("Gradient of e: ", e.grad)

    d.backward()

    print("Backprop Gradients")
    print("Gradient of a: ", a.grad)
    print("Gradient of b: ", b.grad)
    print("Gradient of c: ", c.grad)
    print("Gradient of d: ", d.grad)
    print("Gradient of e: ", e.grad)



if __name__ == "__main__":
    main()
