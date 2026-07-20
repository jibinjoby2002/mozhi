def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]

KEYWORDS = [
    "parayu",
    "il vekkuka",
    "engil",
    "allenkil",
    "avasanam",
    "avarthikkuka",
    "pravarthanam",
    "thirike",
    "vilikku",
    "chodikku"
]

def tokenize(lines):
    tokens = []
    
    for line in lines:
        # Handle comments
        if line.startswith('#'):
            continue
            
        if line.startswith("parayu "):
            value = line[7:].strip()
            tokens.append(("PRINT", value))

        elif " il vekkuka" in line:
            # Find the position of " il vekkuka"
            end_pos = line.index(" il vekkuka")
            text = line[:end_pos].strip()
            
            # Split from the right to get value and name
            # Example: "counter - 1 counter" -> value = "counter - 1", name = "counter"
            if ' ' in text:
                # Find the last space to separate value and variable name
                last_space = text.rfind(' ')
                if last_space != -1:
                    value = text[:last_space].strip()
                    name = text[last_space+1:].strip()
                    tokens.append(("VARIABLE", value, name))
                else:
                    # If no space, it's a simple assignment like "5 x"
                    value, name = text.split(" ", 1)
                    tokens.append(("VARIABLE", value, name))

        elif line.endswith("engil"):
            condition = line.rsplit("engil", 1)[0].strip()
            tokens.append(("IF", condition))

        elif line == "allenkil":
            tokens.append(("ELSE",))

        elif line == "avasanam":
            tokens.append(("END",))
            
        elif line.startswith("avarthikkuka "):
            condition = line[13:].strip()
            tokens.append(("LOOP", condition))
            
        elif line.startswith("pravarthanam "):
            operation = line[13:].strip()
            tokens.append(("OPERATION", operation))
            
        elif line.startswith("thirike "):
            value = line[8:].strip()
            tokens.append(("RETURN", value))
            
        elif line.startswith("vilikku "):
            func_name = line[8:].strip()
            tokens.append(("CALL", func_name))
            
        elif line.startswith("chodikku "):
            var_name = line[9:].strip()
            tokens.append(("INPUT", var_name))

    return tokens