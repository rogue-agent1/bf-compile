#!/usr/bin/env python3
"""bf_compile - Compile Brainfuck to Python."""
import sys

def compile_bf(code):
    lines = ['#!/usr/bin/env python3', 'import sys', 'tape=[0]*30000', 'ptr=0']
    indent = 0
    i = 0
    while i < len(code):
        c = code[i]
        if c in '+-':
            count = 0
            while i < len(code) and code[i] == c: count += 1; i += 1
            op = '+' if c == '+' else '-'
            lines.append('  '*indent + f'tape[ptr]{op}={count}'); continue
        elif c in '<>':
            count = 0
            while i < len(code) and code[i] == c: count += 1; i += 1
            op = '+' if c == '>' else '-'
            lines.append('  '*indent + f'ptr{op}={count}'); continue
        elif c == '.': lines.append('  '*indent + 'sys.stdout.write(chr(tape[ptr]%256))')
        elif c == ',': lines.append('  '*indent + 'tape[ptr]=ord(sys.stdin.read(1)or chr(0))')
        elif c == '[': lines.append('  '*indent + 'while tape[ptr]:'); indent += 1
        elif c == ']': indent -= 1
        i += 1
    return '\n'.join(lines)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: bf_compile.py FILE [-o OUTPUT.py] | bf_compile.py -e CODE"); return
    if args[0] == '-e': code = args[1]
    else: code = open(args[0]).read()
    py = compile_bf(code)
    if '-o' in args:
        with open(args[args.index('-o')+1], 'w') as f: f.write(py)
        print(f"Compiled to {args[args.index('-o')+1]}")
    else: print(py)

if __name__ == '__main__': main()
