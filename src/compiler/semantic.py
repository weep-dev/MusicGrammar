from dataclasses import dataclass, field

from compiler.ast_nodes import *


INSTRUMENTS = {
    "piano": 0,
    "electric_piano": 4,
    "guitar": 24,
    "violin": 40,
    "viola": 41,
    "cello": 42,
    "trumpet": 56,
    "flute": 73,
    "clarinet": 71,
    "acoustic_bass": 32,
}


@dataclass
class Scope:
    parent: object = None
    variables: dict = field(default_factory=dict)
    music_variables: dict = field(default_factory=dict)

    def find_variable(self, name):
        if name in self.variables:
            return self.variables[name]

        if self.parent:
            return self.parent.find_variable(name)

        return None

    def find_music_variable(self, name):
        if name in self.music_variables:
            return self.music_variables[name]

        if self.parent:
            return self.parent.find_music_variable(name)

        return None


class MusicLangSemanticAnalyzer:

    def __init__(self):
        self.errors = []
        self.scope = None

    def analyze(self, ast):
        self.errors = []
        self.scope = Scope()

        if isinstance(ast, ProgramNode):
            self._analyze_statements(ast.statements)
        else:
            self._error(0, "A raiz da AST não é um programa válido.")

        return self.errors

    def _error(self, line, message):
        self.errors.append({
            "line": line,
            "message": message
        })

    def _analyze_statements(self, statements):
        for statement in statements:
            self._analyze_statement(statement)

    def _analyze_statement(self, node):

        if isinstance(node, VariableDeclarationNode):
            self._analyze_declaration(node)

        elif isinstance(node, AssignmentNode):
            self._analyze_assignment(node)

        elif isinstance(node, MusicAssignmentNode):
            self._analyze_music_assignment(node)

        elif isinstance(node, IfNode):
            self._analyze_if(node)

        elif isinstance(node, WhileNode):
            self._analyze_while(node)

        elif isinstance(node, TempoNode):
            self._analyze_numeric_setting(
                node.value, node.line, "BPM", 20, 300
            )

        elif isinstance(node, VolumeNode):
            self._analyze_numeric_setting(
                node.value, node.line, "Volume", 0, 100
            )

        elif isinstance(node, InstrumentNode):
            self._analyze_instrument(node)

        elif isinstance(node, SoundfontNode):
            pass

        elif isinstance(node, MusicPlaybackNode):
            for element in node.elements:
                self._check_music_element(element)

        elif isinstance(node, ParallelNode):
            self._analyze_parallel(node)

        elif isinstance(node, BlockNode):
            self._analyze_block(node)

        else:
            self._error(
                getattr(node, "line", 0),
                f"Instrução não reconhecida: {type(node).__name__}."
            )


    def _analyze_parallel(self, node):
        if not node.tracks:
            self._error(node.line, "O bloco parallel precisa ter ao menos uma pista.")
            return

        track_names = set()

        for track in node.tracks:
            if track.name in track_names:
                self._error(
                    track.line,
                    f"A pista '{track.name}' está duplicada neste bloco parallel."
                )
            track_names.add(track.name)

            if track.instrument.isdigit():
                code = int(track.instrument)
                if not 0 <= code <= 127:
                    self._error(
                        track.line,
                        f"Código de instrumento GM inválido: {code}."
                    )
            elif track.instrument not in INSTRUMENTS:
                self._error(
                    track.line,
                    f"Instrumento '{track.instrument}' não reconhecido."
                )

            volume_type = self._infer_expression(track.volume)
            if volume_type not in ("int", "float", "unknown"):
                self._error(
                    track.line,
                    f"O volume da pista '{track.name}' precisa ser numérico."
                )

            volume_value = self._constant_value(track.volume)
            if volume_value is not None and not 0 <= volume_value <= 100:
                self._error(
                    track.line,
                    f"O volume da pista '{track.name}' precisa estar entre 0 e 100."
                )

            for element in track.elements:
                self._check_music_element(element)

    def _analyze_declaration(self, node):
        name = node.name
        declared_type = node.var_type

        if name in self.scope.variables:
            self._error(
                node.line,
                f"A variável '{name}' já foi declarada neste escopo."
            )
            self._infer_expression(node.value)
            return

        if declared_type not in ("int", "float", "string"):
            self._error(
                node.line,
                f"Tipo de variável inválido: '{declared_type}'."
            )
            return

        value_type = self._infer_expression(node.value)

        if self._compatible(declared_type, value_type):
            self.scope.variables[name] = declared_type
        else:
            self._error(
                node.line,
                f"Não é possível atribuir um valor do tipo "
                f"'{value_type}' à variável '{name}' do tipo "
                f"'{declared_type}'."
            )

    def _analyze_assignment(self, node):
        declared_type = self.scope.find_variable(node.name)

        if declared_type is None:
            self._error(
                node.line,
                f"A variável '{node.name}' não foi declarada."
            )
            self._infer_expression(node.value)
            return

        value_type = self._infer_expression(node.value)

        if not self._compatible(declared_type, value_type):
            self._error(
                node.line,
                f"Atribuição incompatível: variável '{node.name}' "
                f"é do tipo '{declared_type}', mas recebeu "
                f"'{value_type}'."
            )

    def _analyze_music_assignment(self, node):
        if node.name in self.scope.music_variables:
            self._error(
                node.line,
                f"A variável musical '{node.name}' "
                f"já foi declarada neste escopo."
            )
            return

        self._check_music_element(node.sequence)

        self.scope.music_variables[node.name] = "music"

    def _analyze_if(self, node):
        self._check_condition(node.condition)

        self._analyze_block(node.then_block)

        if node.else_block:
            self._analyze_block(node.else_block)

    def _analyze_while(self, node):
        self._check_condition(node.condition)
        self._analyze_block(node.body)

    def _analyze_block(self, block):
        previous_scope = self.scope
        self.scope = Scope(parent=previous_scope)

        self._analyze_statements(block.statements)

        self.scope = previous_scope

    def _check_condition(self, condition):
        if not isinstance(condition, ComparisonNode):
            self._infer_expression(condition)
            self._error(
                condition.line,
                "A condição precisa utilizar um operador de comparação."
            )
            return

        left_type = self._infer_expression(condition.left)
        right_type = self._infer_expression(condition.right)
        operator = condition.operator

        if left_type == "unknown" or right_type == "unknown":
            return

        if operator in ("==", "!="):
            compatible = (
                left_type == right_type
                or (
                    left_type in ("int", "float")
                    and right_type in ("int", "float")
                )
            )

            if not compatible:
                self._error(
                    condition.line,
                    f"Não é possível comparar '{left_type}' "
                    f"com '{right_type}' usando '{operator}'."
                )

        elif left_type not in ("int", "float") or right_type not in (
            "int", "float"
        ):
            self._error(
                condition.line,
                f"O operador '{operator}' exige valores numéricos."
            )

    def _infer_expression(self, node):

        if isinstance(node, LiteralNode):
            return node.literal_type

        if isinstance(node, IdentifierNode):
            var_type = self.scope.find_variable(node.name)

            if var_type is None:
                self._error(
                    node.line,
                    f"A variável '{node.name}' não foi declarada."
                )
                return "unknown"

            return var_type

        if isinstance(node, UnaryOperationNode):
            operand_type = self._infer_expression(node.operand)

            if operand_type not in ("int", "float", "unknown"):
                self._error(
                    node.line,
                    "O operador unário exige um valor numérico."
                )
                return "unknown"

            return operand_type

        if isinstance(node, BinaryOperationNode):
            left_type = self._infer_expression(node.left)
            right_type = self._infer_expression(node.right)

            if left_type == "unknown" or right_type == "unknown":
                return "unknown"

            if left_type not in ("int", "float") or right_type not in (
                "int", "float"
            ):
                self._error(
                    node.line,
                    f"O operador '{node.operator}' exige "
                    f"operandos numéricos."
                )
                return "unknown"

            if node.operator == "/":
                self._check_division_by_zero(node)
                return "float"

            if "float" in (left_type, right_type):
                return "float"

            return "int"

        self._error(
            getattr(node, "line", 0),
            f"Expressão não reconhecida: {type(node).__name__}."
        )
        return "unknown"

    def _check_division_by_zero(self, node):
        value = self._constant_value(node.right)

        if value == 0:
            self._error(
                node.line,
                "Divisão por zero."
            )

    def _constant_value(self, node):
        if isinstance(node, LiteralNode):
            if node.literal_type in ("int", "float"):
                return node.value

        if isinstance(node, UnaryOperationNode):
            value = self._constant_value(node.operand)

            if value is None:
                return None

            return -value if node.operator == "-" else value

        if isinstance(node, BinaryOperationNode):
            left = self._constant_value(node.left)
            right = self._constant_value(node.right)

            if left is None or right is None:
                return None

            try:
                if node.operator == "+":
                    return left + right
                if node.operator == "-":
                    return left - right
                if node.operator == "*":
                    return left * right
                if node.operator == "/":
                    return left / right
            except (ZeroDivisionError, TypeError):
                return None

        return None

    def _compatible(self, expected, received):
        if expected == received:
            return True

        # Conversão implícita permitida: int para float.
        return expected == "float" and received == "int"

    def _analyze_numeric_setting(self, expression, line, name, minimum, maximum):
        value_type = self._infer_expression(expression)

        if value_type not in ("int", "float", "unknown"):
            self._error(
                line,
                f"{name} precisa receber um valor numérico."
            )
            return

        value = self._constant_value(expression)

        if value is not None and not minimum <= value <= maximum:
            self._error(
                line,
                f"{name} precisa estar entre {minimum} e {maximum}."
            )

    def _analyze_instrument(self, node):
        instrument = node.instrument

        if instrument.isdigit():
            code = int(instrument)

            if not 0 <= code <= 127:
                self._error(
                    node.line,
                    f"Código de instrumento GM inválido: {code}. "
                    "O intervalo permitido é de 0 a 127."
                )

        elif instrument not in INSTRUMENTS:
            self._error(
                node.line,
                f"Instrumento '{instrument}' não reconhecido."
            )

    def _check_music_element(self, node):

        if isinstance(node, NoteNode):
            self._check_note(node)

        elif isinstance(node, RestNode):
            if node.duration <= 0:
                self._error(
                    node.line,
                    "A duração de uma pausa precisa ser maior que zero."
                )

        elif isinstance(node, MusicVariableNode):
            if self.scope.find_music_variable(node.name) is None:
                self._error(
                    node.line,
                    f"A variável musical '{node.name}' não foi declarada."
                )

        elif isinstance(node, SequenceNode):
            for element in node.elements:
                self._check_music_element(element)

        elif isinstance(node, RepeatNode):
            self._check_music_element(node.element)

            times_type = self._infer_expression(node.times)

            if times_type not in ("int", "unknown"):
                self._error(
                    node.line,
                    "A quantidade de repetições precisa ser um inteiro."
                )

            times = self._constant_value(node.times)

            if times is not None and times < 0:
                self._error(
                    node.line,
                    "A quantidade de repetições não pode ser negativa."
                )

        else:
            self._error(
                getattr(node, "line", 0),
                f"Elemento musical não reconhecido: "
                f"{type(node).__name__}."
            )


    def _check_note(self, node):
        if node.note not in "CDEFGAB":
            self._error(
                node.line,
                f"Nota musical inválida: '{node.note}'."
            )

        if node.accidental not in ("", "#", "b"):
            self._error(
                node.line,
                f"Acidente musical inválido: '{node.accidental}'."
            )

        if node.octave is not None and not 0 <= node.octave <= 8:
            self._error(
                node.line,
                f"Oitava inválida: {node.octave}. "
                "O intervalo permitido é de 0 a 8."
            )

        if node.duration <= 0:
            self._error(
                node.line,
                "A duração de uma nota precisa ser maior que zero."
            )
