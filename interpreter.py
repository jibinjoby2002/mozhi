from nodes import VariableNode, PrintNode, IfNode, LoopNode, OperationNode, ReturnNode, CallNode, InputNode

variables = {}
functions = {}
current_function = None
function_stack = []

def evaluate_expression(expr):
    """Evaluate arithmetic expressions with proper operator precedence"""
    expr = str(expr).strip()
    
    # Check if it's a variable
    if expr in variables:
        return variables[expr]
    
    # Check if it's a string
    if expr.startswith('"') and expr.endswith('"'):
        return expr[1:-1]
    
    # Check if it's a boolean
    if expr.lower() == 'true':
        return True
    if expr.lower() == 'false':
        return False
    
    # Check if it's a number
    try:
        if '.' in expr:
            return float(expr)
        return int(expr)
    except ValueError:
        pass
    
    # Handle parentheses
    while '(' in expr and ')' in expr:
        try:
            start = expr.rindex('(')
            end = expr.index(')', start)
            inner = expr[start+1:end]
            result = evaluate_expression(inner)
            expr = expr[:start] + str(result) + expr[end+1:]
            expr = expr.strip()
        except:
            break
    
    # Check if expression contains operators
    # First handle multiplication, division, modulo
    for op in ['*', '/', '%']:
        if op in expr:
            parts = expr.split(op)
            if len(parts) == 2:
                left = evaluate_expression(parts[0].strip())
                right = evaluate_expression(parts[1].strip())
                if op == '*':
                    return left * right
                elif op == '/':
                    return left / right if right != 0 else 0
                elif op == '%':
                    return left % right
    
    # Then handle addition and subtraction
    for op in ['+', '-']:
        if op in expr:
            parts = expr.split(op)
            if len(parts) == 2:
                left = evaluate_expression(parts[0].strip())
                right = evaluate_expression(parts[1].strip())
                if op == '+':
                    return left + right
                elif op == '-':
                    return left - right
    
    # If nothing else, return as is
    return expr

def evaluate_condition(condition):
    """Evaluate comparison conditions"""
    condition = str(condition).strip()
    
    # Handle NOT operator
    if condition.startswith('!'):
        return not evaluate_condition(condition[1:].strip())
    
    # Handle logical operators
    if ' && ' in condition:
        parts = condition.split(' && ')
        return all(evaluate_condition(p.strip()) for p in parts)
    elif ' || ' in condition:
        parts = condition.split(' || ')
        return any(evaluate_condition(p.strip()) for p in parts)
    
    # Handle comparison operators
    operators = ['<=', '>=', '==', '!=', '<', '>']
    for op in operators:
        if op in condition:
            left, right = condition.split(op, 1)
            left_val = evaluate_expression(left.strip())
            right_val = evaluate_expression(right.strip())
            
            if op == '<':
                return left_val < right_val
            elif op == '>':
                return left_val > right_val
            elif op == '<=':
                return left_val <= right_val
            elif op == '>=':
                return left_val >= right_val
            elif op == '==':
                return left_val == right_val
            elif op == '!=':
                return left_val != right_val
    
    return False

def get_value(value):
    """Get value from variable or literal"""
    value = str(value).strip()

    if value in variables:
        return variables[value]

    try:
        if '.' in value:
            return float(value)
        return int(value)
    except ValueError:
        pass

    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    
    if value.lower() == 'true':
        return True
    if value.lower() == 'false':
        return False

    return value

def execute_function(func_name, args):
    """Execute a defined function"""
    if func_name not in functions:
        print(f"Error: Function '{func_name}' not defined")
        return None
    
    func_info = functions[func_name]
    params = func_info['params']
    body = func_info['body']
    
    global variables
    old_variables = variables.copy()
    
    if len(args) != len(params):
        print(f"Error: Function '{func_name}' expects {len(params)} arguments, got {len(args)}")
        return None
    
    for i, param in enumerate(params):
        variables[param] = evaluate_expression(args[i])
    
    result = None
    try:
        for node in body:
            if isinstance(node, ReturnNode):
                result = evaluate_expression(node.value)
                break
            else:
                execute_node(node)
    except Exception as e:
        print(f"Error in function '{func_name}': {e}")
    
    variables = old_variables
    return result

def execute_node(node):
    """Execute a single node"""
    global variables, current_function
    
    if isinstance(node, VariableNode):
        try:
            value = evaluate_expression(node.value)
            variables[node.name] = value
        except Exception as e:
            variables[node.name] = get_value(node.value)

    elif isinstance(node, PrintNode):
        print(get_value(node.value))

    elif isinstance(node, IfNode):
        if evaluate_condition(node.condition):
            execute_block(node.true_block)
        else:
            execute_block(node.false_block)

    elif isinstance(node, LoopNode):
        max_iterations = 1000
        count = 0
        
        while count < max_iterations:
            try:
                # Check condition
                condition_result = evaluate_condition(node.condition)
                
                if not condition_result:
                    break
                
                # Execute loop body
                for inner_node in node.body:
                    if isinstance(inner_node, VariableNode):
                        try:
                            # CRITICAL: Evaluate the expression and update variable
                            value = evaluate_expression(inner_node.value)
                            variables[inner_node.name] = value
                        except Exception as e:
                            variables[inner_node.name] = get_value(inner_node.value)
                    elif isinstance(inner_node, PrintNode):
                        print(get_value(inner_node.value))
                    elif isinstance(inner_node, InputNode):
                        user_input = input()
                        variables[inner_node.var_name] = user_input
                    elif isinstance(inner_node, IfNode):
                        if evaluate_condition(inner_node.condition):
                            execute_block(inner_node.true_block)
                        else:
                            execute_block(inner_node.false_block)
                    elif isinstance(inner_node, LoopNode):
                        execute_node(inner_node)
                
                count += 1
                
            except Exception as e:
                print(f"Error in loop: {e}")
                break
        
        if count >= max_iterations:
            print("Warning: Loop exceeded maximum iterations")

    elif isinstance(node, OperationNode):
        func_def = node.operation
        if '(' in func_def and ')' in func_def:
            func_name = func_def[:func_def.index('(')].strip()
            params_str = func_def[func_def.index('(')+1:func_def.index(')')]
            params = [p.strip() for p in params_str.split(',')] if params_str else []
            functions[func_name] = {'params': params, 'body': []}
            current_function = func_name

    elif isinstance(node, ReturnNode):
        pass

    elif isinstance(node, CallNode):
        func_name = node.func_name
        args = []
        if '(' in func_name and ')' in func_name:
            func_name = func_name[:func_name.index('(')].strip()
            args_str = node.func_name[node.func_name.index('(')+1:node.func_name.index(')')]
            args = [arg.strip() for arg in args_str.split(',')] if args_str else []
        
        result = execute_function(func_name, args)
        if result is not None:
            return result

    elif isinstance(node, InputNode):
        user_input = input()
        variables[node.var_name] = user_input

def execute_block(nodes):
    """Execute a block of nodes"""
    for node in nodes:
        if isinstance(node, ReturnNode):
            return evaluate_expression(node.value)
        execute_node(node)
    return None

def execute(nodes):
    """Main execution entry point"""
    current_func = None
    
    for node in nodes:
        if isinstance(node, OperationNode):
            func_def = node.operation
            if '(' in func_def and ')' in func_def:
                func_name = func_def[:func_def.index('(')].strip()
                params_str = func_def[func_def.index('(')+1:func_def.index(')')]
                params = [p.strip() for p in params_str.split(',')] if params_str else []
                functions[func_name] = {'params': params, 'body': []}
                current_func = func_name
        elif current_func and not isinstance(node, OperationNode):
            functions[current_func]['body'].append(node)
        elif not current_func:
            execute_node(node)
    
    return None