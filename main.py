from engine.value import Value

def main():
    a = Value(10, label="a")
    b = Value(20, label="b")
    print(a)
    print(b)
    c = a + b
    c.label = "c"
    print(c)

    print("a", a._prev)
    print("b", b._prev)
    print("c", c._prev)
    print("c_op", c._op)



if __name__ == "__main__":
    main()
