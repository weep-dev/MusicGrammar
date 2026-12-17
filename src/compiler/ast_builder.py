
from generated.MusicLangVisitor import MusicLangVisitor

from compiler.ast_nodes import *


class MusicLangASTBuilder(MusicLangVisitor):

    def visitProgram(self, ctx):
        statements = [
            self.visit(statement)
            for statement in ctx.statement()
        ]

        return ProgramNode(
            line=ctx.start.line,
            statements=statements
        )

    def visitStatement(self, ctx):
        return self.visit(ctx.getChild(0))

    def visitVariableDeclaration(self, ctx):
        return VariableDeclarationNode(
            line=ctx.start.line,
            var_type=ctx.typeName().getText(),
            name=ctx.ID().getText(),
            value=self.visit(ctx.expression())
        )

    def visitAssignment(self, ctx):
        return AssignmentNode(
            line=ctx.start.line,
            name=ctx.ID().getText(),
            value=self.visit(ctx.expression())
        )

    def visitIfStatement(self, ctx):
        blocks = ctx.block()

        return IfNode(
            line=ctx.start.line,
            condition=self.visit(ctx.condition()),
            then_block=self.visit(blocks[0]),
            else_block=self.visit(blocks[1]) if len(blocks) > 1 else None
        )

    def visitWhileStatement(self, ctx):
        return WhileNode(
            line=ctx.start.line,
            condition=self.visit(ctx.condition()),
            body=self.visit(ctx.block())
        )

    def visitBlock(self, ctx):
        return BlockNode(
            line=ctx.start.line,
            statements=[
                self.visit(statement)
                for statement in ctx.statement()
            ]
        )

    def visitTempoStatement(self, ctx):
        return TempoNode(
            line=ctx.start.line,
            value=self.visit(ctx.expression())
        )

    def visitInstrumentStatement(self, ctx):
        return InstrumentNode(
            line=ctx.start.line,
            instrument=ctx.getChild(1).getText()
        )

    def visitVolumeStatement(self, ctx):
        return VolumeNode(
            line=ctx.start.line,
            value=self.visit(ctx.expression())
        )

    def visitSoundfontStatement(self, ctx):
        return SoundfontNode(
            line=ctx.start.line,
            soundfont=ctx.getChild(2).getText()
        )

    def visitMusicAssignment(self, ctx):
        return MusicAssignmentNode(
            line=ctx.start.line,
            name=ctx.MUSIC_ID().getText(),
            sequence=self.visit(ctx.musicSequence())
        )

    def visitMusicSequence(self, ctx):
        return SequenceNode(
            line=ctx.start.line,
            elements=[
                self.visit(element)
                for element in ctx.musicExpression()
            ]
        )

    def visitMusicPlayback(self, ctx):
        return MusicPlaybackNode(
            line=ctx.start.line,
            elements=[
                self.visit(element)
                for element in ctx.musicExpression()
            ]
        )

    def visitMusicExpression(self, ctx):
        atom = self.visit(ctx.musicAtom())

        if ctx.expression():
            return RepeatNode(
                line=ctx.start.line,
                element=atom,
                times=self.visit(ctx.expression())
            )

        return atom

    def visitMusicAtom(self, ctx):
        if ctx.NOTE():
            return self._build_note(
                ctx.NOTE().getText(),
                ctx.start.line
            )

        if ctx.REST():
            return self._build_rest(
                ctx.REST().getText(),
                ctx.start.line
            )

        if ctx.MUSIC_ID():
            return MusicVariableNode(
                line=ctx.start.line,
                name=ctx.MUSIC_ID().getText()
            )

        return SequenceNode(
            line=ctx.start.line,
            elements=[
                self.visit(element)
                for element in ctx.musicExpression()
            ]
        )

    def visitParallelStatement(self, ctx):
        return ParallelNode(
            line=ctx.start.line,
            tracks=[
                self.visit(track)
                for track in ctx.trackDeclaration()
            ]
        )

    def visitTrackDeclaration(self, ctx):
        instrument_node = self.visit(ctx.instrumentStatement())
        volume_node = self.visit(ctx.volumeStatement())
        playback_node = self.visit(ctx.musicPlayback())

        return TrackNode(
            line=ctx.start.line,
            name=ctx.ID().getText(),
            instrument=instrument_node.instrument,
            volume=volume_node.value,
            elements=playback_node.elements
        )

    def visitCondition(self, ctx):
        expressions = ctx.expression()

        left = self.visit(expressions[0])

        if ctx.comparisonOperator():
            return ComparisonNode(
                line=ctx.start.line,
                left=left,
                operator=ctx.comparisonOperator().getText(),
                right=self.visit(expressions[1])
            )

        return left

    def visitExpression(self, ctx):
        return self.visit(ctx.additiveExpression())

    def visitAdditiveExpression(self, ctx):
        return self._build_binary_expression(ctx)

    def visitMultiplicativeExpression(self, ctx):
        return self._build_binary_expression(ctx)

    def _build_binary_expression(self, ctx):
        children = list(ctx.getChildren())

        result = self.visit(children[0])

        index = 1

        while index < len(children):
            operator = children[index].getText()
            right = self.visit(children[index + 1])

            result = BinaryOperationNode(
                line=ctx.start.line,
                left=result,
                operator=operator,
                right=right
            )

            index += 2

        return result

    def visitUnaryExpression(self, ctx):
        if ctx.primaryExpression():
            return self.visit(ctx.primaryExpression())

        return UnaryOperationNode(
            line=ctx.start.line,
            operator=ctx.getChild(0).getText(),
            operand=self.visit(ctx.unaryExpression())
        )

    def visitPrimaryExpression(self, ctx):
        if ctx.INT():
            return LiteralNode(
                line=ctx.start.line,
                value=int(ctx.INT().getText()),
                literal_type="int"
            )

        if ctx.DECIMAL():
            return LiteralNode(
                line=ctx.start.line,
                value=float(ctx.DECIMAL().getText()),
                literal_type="float"
            )

        if ctx.STRING():
            value = ctx.STRING().getText()[1:-1]

            return LiteralNode(
                line=ctx.start.line,
                value=value,
                literal_type="string"
            )

        if ctx.ID():
            return IdentifierNode(
                line=ctx.start.line,
                name=ctx.ID().getText()
            )

        return self.visit(ctx.expression())

    def _build_note(self, text, line):
        note_part, separator, duration_part = text.partition(":")

        note_letter = note_part[0]
        accidental = ""
        octave = None

        remaining = note_part[1:]

        if remaining and remaining[0] in "#b":
            accidental = remaining[0]
            remaining = remaining[1:]

        if remaining:
            octave = int(remaining)

        duration = float(duration_part) if separator else 1.0

        return NoteNode(
            line=line,
            note=note_letter,
            accidental=accidental,
            octave=octave,
            duration=duration
        )

    def _build_rest(self, text, line):
        _, separator, duration_part = text.partition(":")

        duration = float(duration_part) if separator else 1.0

        return RestNode(
            line=line,
            duration=duration
        )
