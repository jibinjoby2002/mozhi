from nodes import (VariableNode, PrintNode, IfNode, LoopNode, 
                   OperationNode, ReturnNode, CallNode, InputNode)

def parse(tokens):
    program = []
    i = 0

    while i < len(tokens):
        token = tokens[i]

        # Variable
        if token[0] == "VARIABLE":
            program.append(VariableNode(token[2], token[1]))

        # Print
        elif token[0] == "PRINT":
            program.append(PrintNode(token[1]))

        # IF
        elif token[0] == "IF":
            condition = token[1]
            i += 1
            true_block = []
            false_block = []
            current = true_block

            while i < len(tokens):
                t = tokens[i]
                
                if t[0] == "ELSE":
                    current = false_block
                    i += 1
                    continue

                elif t[0] == "END":
                    break

                elif t[0] == "PRINT":
                    current.append(PrintNode(t[1]))
                elif t[0] == "VARIABLE":
                    current.append(VariableNode(t[2], t[1]))
                elif t[0] == "LOOP":
                    # Parse nested loop
                    loop_condition = t[1]
                    i += 1
                    loop_body = []
                    while i < len(tokens):
                        inner_t = tokens[i]
                        if inner_t[0] == "END":
                            break
                        elif inner_t[0] == "PRINT":
                            loop_body.append(PrintNode(inner_t[1]))
                        elif inner_t[0] == "VARIABLE":
                            loop_body.append(VariableNode(inner_t[2], inner_t[1]))
                        i += 1
                    current.append(LoopNode(loop_condition, loop_body))
                elif t[0] == "INPUT":
                    current.append(InputNode(t[1]))

                i += 1

            program.append(IfNode(condition, true_block, false_block))

        # LOOP
        elif token[0] == "LOOP":
            condition = token[1]
            i += 1
            body = []

            while i < len(tokens):
                t = tokens[i]

                if t[0] == "END":
                    break

                elif t[0] == "PRINT":
                    body.append(PrintNode(t[1]))
                elif t[0] == "VARIABLE":
                    body.append(VariableNode(t[2], t[1]))
                elif t[0] == "INPUT":
                    body.append(InputNode(t[1]))

                i += 1

            program.append(LoopNode(condition, body))

        # OPERATION (Function definition)
        elif token[0] == "OPERATION":
            program.append(OperationNode(token[1]))

        # RETURN
        elif token[0] == "RETURN":
            program.append(ReturnNode(token[1]))

        # CALL (Function call)
        elif token[0] == "CALL":
            program.append(CallNode(token[1]))
            
        # INPUT
        elif token[0] == "INPUT":
            program.append(InputNode(token[1]))

        i += 1

    return program