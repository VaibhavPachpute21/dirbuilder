import os
import sys

DEFAULT_SKIP = {'.git', '__pycache__', '.DS_Store', '.idea', '.vscode'}
SUPPORTED_EXT = {'.txt', '.md'}

HELP = """
DirBuilder - Print and save your project directory structure

Usage:
  dirbuilder [options] [skip...]

Options:
  -h, --help         Show this help message
  -o <filename>      Output file name (default: structure.txt)
                     Supported formats: .txt, .md
  -v, --verbose      Print the tree in the terminal as well

Examples:
  dirbuilder
  dirbuilder -v
  dirbuilder node_modules build dist
  dirbuilder -o tree.md node_modules build
  dirbuilder -v -o tree.md node_modules build
"""

def build_tree(path, skip, prefix=''):
    entries = sorted(os.listdir(path))
    entries = [e for e in entries if e not in skip]
    lines = []
    for i, entry in enumerate(entries):
        connector = '└── ' if i == len(entries) - 1 else '├── '
        full_path = os.path.join(path, entry)
        lines.append(prefix + connector + entry)
        if os.path.isdir(full_path):
            extension = '    ' if i == len(entries) - 1 else '│   '
            lines.extend(build_tree(full_path, skip, prefix + extension))
    return lines

def main():
    args = sys.argv[1:]
    output_file = 'structure.txt'
    skip = set()
    verbose = False

    i = 0
    while i < len(args):
        if args[i] in ('-h', '--help'):
            print(HELP)
            sys.exit(0)
        elif args[i] in ('-v', '--verbose'):
            verbose = True
            i += 1
        elif args[i] == '-o':
            if i + 1 >= len(args):
                print("Error: -o requires a filename. Example: -o tree.md")
                sys.exit(1)
            output_file = args[i + 1]
            i += 2
        else:
            skip.add(args[i])
            i += 1

    # validate extension
    _, ext = os.path.splitext(output_file)
    ext = ext.lower()

    if ext not in SUPPORTED_EXT:
        if ext == '':
            print(f"Warning: No file extension given. Saving as '{output_file}.txt'")
            output_file += '.txt'
        else:
            print(f"Warning: '{ext}' is not supported. Only .txt and .md are allowed.")
            print(f"         Saving as 'structure.txt' instead.")
            output_file = 'structure.txt'

    skip |= DEFAULT_SKIP
    root = os.path.basename(os.path.abspath('.'))
    tree_lines = [root] + build_tree('.', skip)
    output = '\n'.join(tree_lines)

    if verbose:
        print(output + '\n')

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(output + '\n')
    print(f'✓ Saved to {output_file}')