# Generated from ./grammar/MusicLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MusicLangParser import MusicLangParser
else:
    from MusicLangParser import MusicLangParser

# This class defines a complete generic visitor for a parse tree produced by MusicLangParser.

class MusicLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MusicLangParser#program.
    def visitProgram(self, ctx:MusicLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#statement.
    def visitStatement(self, ctx:MusicLangParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#variableDeclaration.
    def visitVariableDeclaration(self, ctx:MusicLangParser.VariableDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#typeName.
    def visitTypeName(self, ctx:MusicLangParser.TypeNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#assignment.
    def visitAssignment(self, ctx:MusicLangParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#ifStatement.
    def visitIfStatement(self, ctx:MusicLangParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#whileStatement.
    def visitWhileStatement(self, ctx:MusicLangParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#block.
    def visitBlock(self, ctx:MusicLangParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#tempoStatement.
    def visitTempoStatement(self, ctx:MusicLangParser.TempoStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#instrumentStatement.
    def visitInstrumentStatement(self, ctx:MusicLangParser.InstrumentStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#volumeStatement.
    def visitVolumeStatement(self, ctx:MusicLangParser.VolumeStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#soundfontStatement.
    def visitSoundfontStatement(self, ctx:MusicLangParser.SoundfontStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#musicAssignment.
    def visitMusicAssignment(self, ctx:MusicLangParser.MusicAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#musicSequence.
    def visitMusicSequence(self, ctx:MusicLangParser.MusicSequenceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#musicPlayback.
    def visitMusicPlayback(self, ctx:MusicLangParser.MusicPlaybackContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#musicExpression.
    def visitMusicExpression(self, ctx:MusicLangParser.MusicExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#musicAtom.
    def visitMusicAtom(self, ctx:MusicLangParser.MusicAtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#parallelStatement.
    def visitParallelStatement(self, ctx:MusicLangParser.ParallelStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#trackDeclaration.
    def visitTrackDeclaration(self, ctx:MusicLangParser.TrackDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#condition.
    def visitCondition(self, ctx:MusicLangParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#comparisonOperator.
    def visitComparisonOperator(self, ctx:MusicLangParser.ComparisonOperatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#expression.
    def visitExpression(self, ctx:MusicLangParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#additiveExpression.
    def visitAdditiveExpression(self, ctx:MusicLangParser.AdditiveExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#multiplicativeExpression.
    def visitMultiplicativeExpression(self, ctx:MusicLangParser.MultiplicativeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#unaryExpression.
    def visitUnaryExpression(self, ctx:MusicLangParser.UnaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicLangParser#primaryExpression.
    def visitPrimaryExpression(self, ctx:MusicLangParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)



del MusicLangParser