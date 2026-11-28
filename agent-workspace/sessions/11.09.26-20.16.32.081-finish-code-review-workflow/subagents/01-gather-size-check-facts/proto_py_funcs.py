import ast, sys
# prototype: list every function/method with start/end line, flag over LIMIT
path, limit = sys.argv[1], int(sys.argv[2])
src = open(path, encoding="utf-8").read()
tree = ast.parse(src)
rows = []
def walk(node, prefix=""):
    for ch in ast.iter_child_nodes(node):
        if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef)):
            name = prefix + ch.name
            rows.append((name, ch.lineno, ch.end_lineno, ch.end_lineno - ch.lineno + 1))
            walk(ch, name + ".")
        elif isinstance(ch, ast.ClassDef):
            walk(ch, prefix + ch.name + ".")
        else:
            walk(ch, prefix)
walk(tree)
print("total functions/methods:", len(rows))
over = [r for r in rows if r[3] > limit]
print("over", limit, "lines:", len(over))
for n, s, e, l in over:
    print(f"{n}\tstart={s}\tend={e}\tlines={l}")
if len(sys.argv) > 3:
    print("--- all ---")
    for n, s, e, l in rows: print(f"{n}\t{s}\t{e}\t{l}")
