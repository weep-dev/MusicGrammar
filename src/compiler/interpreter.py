
from dataclasses import dataclass
from compiler.ast_nodes import *
import math


@dataclass
class MusicEvent:
    note: str
    accidental: str
    octave: int
    duration: float
    duration_seconds: float
    start_time: float
    frequency: float
    instrument: str
    instrument_program: int
    volume: float
    tempo: float
    line: int

    # Associação com o nó da AST que originou o evento.
    source_node_id: int
    source_node_type: str


class ReturnSignal(Exception):
    pass


class MusicLangRuntimeError(Exception):
    pass


class MusicLangInterpreter:

    MAX_LOOP_ITERATIONS = 10000
    MAX_EVENTS = 100000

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

    def __init__(self):
        self.variables = {}
        self.music_variables = {}

        self.current_time = 0.0

        self.tempo = 120
        self.instrument = "piano"
        self.volume = 80

        self.events = []
        self.loop_iterations = 0

        # Mapeia o identificador de cada nó para o próprio nó da AST.
        self.source_nodes = {}

    def execute(self, ast):
        self.variables = {}
        self.music_variables = {}

        self.current_time = 0.0

        self.tempo = 120
        self.instrument = "piano"
        self.volume = 80

        self.events = []
        self.loop_iterations = 0
        self.source_nodes = {}

        if not isinstance(ast, ProgramNode):
            raise MusicLangRuntimeError("AST inválida.")

        self._execute_statements(ast.statements)

        return self.events

    def _execute_statements(self, statements):
        for statement in statements:
            self._execute_statement(statement)

    def _execute_statement(self, node):

        if isinstance(node, VariableDeclarationNode):
            value = self._evaluate(node.value)
            self.variables[node.name] = value

        elif isinstance(node, AssignmentNode):
            if node.name not in self.variables:
                raise MusicLangRuntimeError(
                    f"Variável '{node.name}' não declarada."
                )

            self.variables[node.name] = self._evaluate(node.value)

        elif isinstance(node, IfNode):
            if self._evaluate_condition(node.condition):
                self._execute_block(node.then_block)
            elif node.else_block:
                self._execute_block(node.else_block)

        elif isinstance(node, WhileNode):
            self._execute_while(node)

        elif isinstance(node, TempoNode):
            self.tempo = self._evaluate(node.value)

        elif isinstance(node, InstrumentNode):
            self.instrument = node.instrument

        elif isinstance(node, VolumeNode):
            self.volume = self._evaluate(node.value)

        elif isinstance(node, MusicAssignmentNode):
            self.music_variables[node.name] = self._flatten_music(
                node.sequence
            )

        elif isinstance(node, MusicPlaybackNode):
            for element in node.elements:
                self._play_music_element(element)

        elif isinstance(node, ParallelNode):
            self._execute_parallel(node)

        elif isinstance(node, SoundfontNode):
            pass

        elif isinstance(node, BlockNode):
            self._execute_block(node)

        else:
            raise MusicLangRuntimeError(
                f"Instrução não suportada: {type(node).__name__}"
            )


    def _execute_parallel(self, node):
        """Executa cada pista a partir do mesmo instante inicial."""
        if not node.tracks:
            return

        parallel_start = self.current_time
        parallel_end = parallel_start

        previous_instrument = self.instrument
        previous_volume = self.volume

        try:
            for track in node.tracks:
                self.current_time = parallel_start
                self.instrument = track.instrument
                self.volume = self._evaluate(track.volume)

                for element in track.elements:
                    self._play_music_element(element)

                parallel_end = max(parallel_end, self.current_time)
        finally:
            self.instrument = previous_instrument
            self.volume = previous_volume
            self.current_time = parallel_end

    def _execute_block(self, block):
        self._execute_statements(block.statements)

    def _execute_while(self, node):
        iterations = 0

        while self._evaluate_condition(node.condition):
            iterations += 1

            if iterations > self.MAX_LOOP_ITERATIONS:
                raise MusicLangRuntimeError(
                    "Limite de iterações do while excedido."
                )

            self._execute_block(node.body)

    def _evaluate_condition(self, node):
        if isinstance(node, ComparisonNode):
            left = self._evaluate(node.left)
            right = self._evaluate(node.right)

            operations = {
                "==": lambda: left == right,
                "!=": lambda: left != right,
                "<": lambda: left < right,
                ">": lambda: left > right,
                "<=": lambda: left <= right,
                ">=": lambda: left >= right,
            }

            return operations[node.operator]()

        return bool(self._evaluate(node))

    def _evaluate(self, node):

        if isinstance(node, LiteralNode):
            return node.value

        if isinstance(node, IdentifierNode):
            if node.name not in self.variables:
                raise MusicLangRuntimeError(
                    f"Variável '{node.name}' não declarada."
                )

            return self.variables[node.name]

        if isinstance(node, UnaryOperationNode):
            value = self._evaluate(node.operand)

            if node.operator == "-":
                return -value

            return +value

        if isinstance(node, BinaryOperationNode):
            left = self._evaluate(node.left)
            right = self._evaluate(node.right)

            if node.operator == "+":
                return left + right

            if node.operator == "-":
                return left - right

            if node.operator == "*":
                return left * right

            if node.operator == "/":
                if right == 0:
                    raise MusicLangRuntimeError(
                        "Divisão por zero durante a execução."
                    )

                return left / right

        raise MusicLangRuntimeError(
            f"Expressão não suportada: {type(node).__name__}"
        )

    
    def _flatten_music(self, node):

        if isinstance(node, (NoteNode, RestNode)):
            return [node]

        if isinstance(node, MusicVariableNode):
            if node.name not in self.music_variables:
                raise MusicLangRuntimeError(
                    f"Variável musical '{node.name}' não declarada."
                )

            return list(self.music_variables[node.name])

        if isinstance(node, SequenceNode):
            result = []

            for element in node.elements:
                result.extend(self._flatten_music(element))

            return result

        if isinstance(node, RepeatNode):
            times = self._evaluate(node.times)

            if not isinstance(times, int) or times < 0:
                raise MusicLangRuntimeError(
                    "Repetição exige um inteiro não negativo."
                )

            if times > self.MAX_EVENTS:
                raise MusicLangRuntimeError(
                    "Quantidade de repetições muito grande."
                )

            content = self._flatten_music(node.element)
            return content * times

        raise MusicLangRuntimeError(
            f"Elemento musical não suportado: {type(node).__name__}"
        )


    
    def _play_music_element(self, node):

        if isinstance(node, NoteNode):
            self._add_note_event(node)

        elif isinstance(node, RestNode):
            if self.tempo <= 0:
                raise MusicLangRuntimeError(
                    "O BPM precisa ser maior que zero."
                )

            if node.duration < 0:
                raise MusicLangRuntimeError(
                    "A duração da pausa não pode ser negativa."
                )

            # A pausa não gera evento MIDI.
            # Apenas avança o relógio musical.
            duration_seconds = node.duration * (60.0 / self.tempo)
            self.current_time += duration_seconds

        elif isinstance(node, MusicVariableNode):
            if node.name not in self.music_variables:
                raise MusicLangRuntimeError(
                    f"Variável musical '{node.name}' não declarada."
                )

            for element in self.music_variables[node.name]:
                self._play_music_element(element)

        elif isinstance(node, SequenceNode):
            for element in node.elements:
                self._play_music_element(element)

        elif isinstance(node, RepeatNode):
            times = self._evaluate(node.times)

            if not isinstance(times, int) or times < 0:
                raise MusicLangRuntimeError(
                    "Repetição exige um inteiro não negativo."
                )

            if (
                times * max(1, len(self._flatten_music(node.element)))
                > self.MAX_EVENTS
            ):
                raise MusicLangRuntimeError(
                    "Quantidade de eventos musicais excedida."
                )

            for _ in range(times):
                self._play_music_element(node.element)

        else:
            raise MusicLangRuntimeError(
                f"Elemento musical não suportado: {type(node).__name__}"
            )


    def _add_note_event(self, note):

        if len(self.events) >= self.MAX_EVENTS:
            raise MusicLangRuntimeError(
                "Limite de eventos musicais excedido."
            )

        if self.tempo <= 0:
            raise MusicLangRuntimeError(
                "O BPM precisa ser maior que zero."
            )

        octave = note.octave if note.octave is not None else 4

        duration_seconds = note.duration * (60.0 / self.tempo)

        frequency = self._get_frequency(
            note.note,
            note.accidental,
            octave
        )

        instrument_program = self._get_instrument_program()

        # Identifica e registra o nó que originou esta nota.
        source_node_id = id(note)
        self.source_nodes[source_node_id] = note

        event = MusicEvent(
            note=note.note,
            accidental=note.accidental,
            octave=octave,
            duration=note.duration,
            duration_seconds=duration_seconds,
            start_time=self.current_time,
            frequency=frequency,
            instrument=self.instrument,
            instrument_program=instrument_program,
            volume=self.volume,
            tempo=self.tempo,
            line=note.line,
            source_node_id=source_node_id,
            source_node_type=type(note).__name__,
        )

        self.events.append(event)

        self.current_time += duration_seconds

    def _get_frequency(self, note, accidental, octave):
        note_values = {
            "C": 0,
            "D": 2,
            "E": 4,
            "F": 5,
            "G": 7,
            "A": 9,
            "B": 11,
        }

        midi_note = (octave + 1) * 12 + note_values[note]

        if accidental == "#":
            midi_note += 1
        elif accidental == "b":
            midi_note -= 1

        return 440.0 * (2 ** ((midi_note - 69) / 12))

    def _get_instrument_program(self):
        if self.instrument.isdigit():
            return int(self.instrument)

        if self.instrument not in self.INSTRUMENTS:
            raise MusicLangRuntimeError(
                f"Instrumento desconhecido: {self.instrument}"
            )

        return self.INSTRUMENTS[self.instrument]
