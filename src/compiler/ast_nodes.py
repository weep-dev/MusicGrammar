from dataclasses import dataclass, field
from typing import Any


@dataclass
class ASTNode:
    line: int = 0


@dataclass
class ProgramNode(ASTNode):
    statements: list = field(default_factory=list)


@dataclass
class BlockNode(ASTNode):
    statements: list = field(default_factory=list)


@dataclass
class VariableDeclarationNode(ASTNode):
    var_type: str = ""
    name: str = ""
    value: Any = None


@dataclass
class AssignmentNode(ASTNode):
    name: str = ""
    value: Any = None


@dataclass
class IfNode(ASTNode):
    condition: Any = None
    then_block: Any = None
    else_block: Any = None


@dataclass
class WhileNode(ASTNode):
    condition: Any = None
    body: Any = None


@dataclass
class BinaryOperationNode(ASTNode):
    left: Any = None
    operator: str = ""
    right: Any = None


@dataclass
class UnaryOperationNode(ASTNode):
    operator: str = ""
    operand: Any = None


@dataclass
class LiteralNode(ASTNode):
    value: Any = None
    literal_type: str = ""


@dataclass
class IdentifierNode(ASTNode):
    name: str = ""


@dataclass
class ComparisonNode(ASTNode):
    left: Any = None
    operator: str = ""
    right: Any = None


@dataclass
class NoteNode(ASTNode):
    note: str = ""
    accidental: str = ""
    octave: int | None = None
    duration: float = 1.0

@dataclass
class RestNode(ASTNode):
    duration: float = 1.0

@dataclass
class MusicVariableNode(ASTNode):
    name: str = ""


@dataclass
class SequenceNode(ASTNode):
    elements: list = field(default_factory=list)


@dataclass
class RepeatNode(ASTNode):
    element: Any = None
    times: Any = None


@dataclass
class MusicAssignmentNode(ASTNode):
    name: str = ""
    sequence: Any = None


@dataclass
class MusicPlaybackNode(ASTNode):
    elements: list = field(default_factory=list)


@dataclass
class TempoNode(ASTNode):
    value: Any = None


@dataclass
class InstrumentNode(ASTNode):
    instrument: str = ""


@dataclass
class VolumeNode(ASTNode):
    value: Any = None


@dataclass
class SoundfontNode(ASTNode):
    soundfont: str = ""


@dataclass
class TrackNode(ASTNode):
    name: str = ""
    instrument: str = "piano"
    volume: Any = 80
    elements: list = field(default_factory=list)


@dataclass
class ParallelNode(ASTNode):
    tracks: list = field(default_factory=list)
