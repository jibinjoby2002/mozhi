class VariableNode:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"VariableNode(name={self.name}, value={self.value})"


class PrintNode:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"PrintNode(value={self.value})"


class IfNode:
    def __init__(self, condition, true_block, false_block):
        self.condition = condition
        self.true_block = true_block
        self.false_block = false_block

    def __repr__(self):
        return f"IfNode(condition={self.condition})"


class LoopNode:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

    def __repr__(self):
        return f"LoopNode(condition={self.condition})"


class OperationNode:
    def __init__(self, operation):
        self.operation = operation

    def __repr__(self):
        return f"OperationNode(operation={self.operation})"


class ReturnNode:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"ReturnNode(value={self.value})"


class CallNode:
    def __init__(self, func_name):
        self.func_name = func_name

    def __repr__(self):
        return f"CallNode(func_name={self.func_name})"


class InputNode:
    def __init__(self, var_name):
        self.var_name = var_name

    def __repr__(self):
        return f"InputNode(var_name={self.var_name})"