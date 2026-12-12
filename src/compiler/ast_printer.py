from dataclasses import fields, is_dataclass
from compiler.ast_nodes import ASTNode


def print_ast(node, indent=0):
    prefix = "  " * indent

    if node is None:
        print(prefix + "None")
        return

    if isinstance(node, list):
        for item in node:
            print_ast(item, indent)
        return

    if not isinstance(node, ASTNode):
        print(prefix + repr(node))
        return

    print(prefix + node.__class__.__name__ + f" (linha {node.line})")

    for item in fields(node):
        if item.name == "line":
            continue

        value = getattr(node, item.name)

        if isinstance(value, ASTNode):
            print(prefix + f"  {item.name}:")
            print_ast(value, indent + 2)

        elif isinstance(value, list):
            print(prefix + f"  {item.name}:")
            for child in value:
                print_ast(child, indent + 2)

        else:
            print(prefix + f"  {item.name}: {value}")
