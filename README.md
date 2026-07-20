Here is the entire content compiled into a single, clean Markdown code block ready for your repository:

```markdown
# 🟢 Mozhi – Malayalam Programming Language

> Programming in your mother tongue.

Mozhi is a simple programming language inspired by Malayalam (Manglish). Built for beginners who want to learn coding without English keywords.

---

## Example

```mozhi
85 score il vekkuka

score >= 50 engil
    parayu "Pass"
allenkil
    parayu "Fail"
avasanam

```

Output: `Pass`

---

## Features

| Keyword | Meaning |
| --- | --- |
| `il vekkuka` | Variable |
| `parayu` | Print |
| `engil` | If |
| `allenkil` | Else |
| `avasanam` | End block |
| `avarthikkuka` | Loop |

---

## How to Run

```bash
git clone [https://github.com/jibinjoby2002/mozhi.git](https://github.com/jibinjoby2002/mozhi.git)
cd mozhi
python main.py hello.moz

```

---

## Examples

### Hello World

```mozhi
parayu "Hello World!"

```

### Loop

```mozhi
1 i il vekkuka
avarthikkuka i <= 5
    parayu i
    i + 1 i il vekkuka
avasanam

```

### Countdown

```mozhi
5 c il vekkuka
avarthikkuka c > 0
    parayu c
    c - 1 c il vekkuka
avasanam

```

---

## Project Structure

```
mozhi/
├── main.py
├── lexer.py
├── parser.py
├── interpreter.py
├── nodes.py
├── examples/
└── README.md

```

---

## Built With

* Python 3
* Custom Lexer & Parser

---

## Author

**Jibin Joby**

* GitHub: [@jibinjoby2002](https://github.com/jibinjoby2002)

---

## License

MIT

---

**Made with ❤️ in Kerala, India**

```

```
