import ast
import operator

class Calculator(ast.NodeVisitor):
    def __init__(self):
        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.USub: operator.neg
        }

    def visit_Expr(self, node):
        return self.visit(node.value)

    def visit_Num(self, node):
        return node.value

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        op = self.operators[type(node.op)]
        return op(left, right)

    def visit_UnaryOp(self, node):
        operand = self.visit(node.operand)
        op = self.operators[type(node.op)]
        return op(operand)

def calculate(expression):
    try:
        node = ast.parse(expression, mode='eval')
        calculator = Calculator()
        return calculator.visit(node)
    except Exception as e:
        return f"Error: {e}"


expression = "3 + 7 * 2"
result = calculate(expression)
print(str(result))