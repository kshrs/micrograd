class Value:
    def __init__(self, val, _children={}, _op='', label=''):
        self.val = val
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _op
        self.label = label if label != '' else "data"

    def __add__(self, other):
        return Value(self.val + other.val, (self, other), '+')

    def __mul__(self, other):
        return Value(self.val * other.val, (self, other), '*')

    def __div__(self, other):
        if other.val == 0.0:
            return None
        return Value(self.val / other.val, (self, other), '/')

    def __sub__(self, other):
        return Value(self.val - other.val, (self, other), '-')

    def __repr__(self):
        return f"Value({self.label}: {self.val})"
