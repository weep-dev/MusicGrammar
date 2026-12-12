from antlr4 import InputStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener

from generated.MusicLangLexer import MusicLangLexer
from generated.MusicLangParser import MusicLangParser

from compiler.ast_builder import MusicLangASTBuilder


class MusicLangErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(
        self, recognizer, offendingSymbol, line,
        column, msg, exception
    ):
        self.errors.append({
            "line": line,
            "column": column,
            "message": msg
        })


class MusicLangAnalyzer:
    def analyze(self, source_code):
        errors = []

        lexer_listener = MusicLangErrorListener()
        lexer = MusicLangLexer(InputStream(source_code))

        lexer.removeErrorListeners()
        lexer.addErrorListener(lexer_listener)

        tokens = CommonTokenStream(lexer)
        tokens.fill()

        errors.extend(
            ("Lexico", error)
            for error in lexer_listener.errors
        )

        parser_listener = MusicLangErrorListener()
        parser = MusicLangParser(tokens)

        parser.removeErrorListeners()
        parser.addErrorListener(parser_listener)

        tree = parser.program()

        errors.extend(
            ("Sintatico", error)
            for error in parser_listener.errors
        )

        ast = None

        if not errors:
            builder = MusicLangASTBuilder()
            ast = builder.visit(tree)

        return {
            "success": len(errors) == 0,
            "tree": tree,
            "ast": ast,
            "parser": parser,
            "tokens": tokens,
            "errors": errors
        }
