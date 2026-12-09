import ast, sys
path, names = sys.argv[1], set(sys.argv[2:])
tree = ast.parse(open(path, encoding="utf-8").read())
print("MODULE:", ast.get_docstring(tree))
for node in ast.walk(tree):
    if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and (node.name in names):
        print("==", node.name, "line", node.lineno, "==")
        print(ast.get_docstring(node))
