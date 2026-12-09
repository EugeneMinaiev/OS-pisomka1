def eval_expr(s):
    words = s.split()
    stack = []
    for word in words:
        if word == "+":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif word == "-":
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        elif word == "*":
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)
        elif word == "/":
            b = stack.pop()
            a = stack.pop()
            stack.append(a // b)
        else:
            stack.append(int(word))
    return stack[-1]


def to_infix(expr):
    words = expr.split()
    stack = []
    for word in words:
        if word in ["+", "-", "*", "/"]:
            b = stack.pop()
            a = stack.pop()
            stack.append("( " + a + " " + word + " " + b + " )")
        else:
            stack.append(word)
    return stack[0]


def to_postfix(expr):
    words = expr.split()
    stack = []
    result = []
    for word in words:
        if word == "(":
            continue
        elif word in ["+", "-", "*", "/"]:
            stack.append(word)
        elif word == ")":
            result.append(stack.pop())
        else:
            result.append(word)
    return " ".join(result)
