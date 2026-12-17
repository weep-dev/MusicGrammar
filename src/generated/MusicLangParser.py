# Generated from ./grammar/MusicLang.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,38,215,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,1,0,5,0,54,
        8,0,10,0,12,0,57,9,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,3,1,72,8,1,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,4,1,4,1,4,1,4,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,92,8,5,1,6,1,6,1,6,1,6,1,6,1,6,1,7,
        1,7,5,7,102,8,7,10,7,12,7,105,9,7,1,7,1,7,1,8,1,8,1,8,1,9,1,9,1,
        9,1,10,1,10,1,10,1,11,1,11,1,11,1,11,1,12,1,12,1,12,1,12,1,13,1,
        13,4,13,128,8,13,11,13,12,13,129,1,13,1,13,1,14,4,14,135,8,14,11,
        14,12,14,136,1,15,1,15,1,15,3,15,142,8,15,1,16,1,16,1,16,1,16,1,
        16,4,16,149,8,16,11,16,12,16,150,1,16,1,16,3,16,155,8,16,1,17,1,
        17,1,17,4,17,160,8,17,11,17,12,17,161,1,17,1,17,1,18,1,18,1,18,1,
        18,1,18,1,18,1,18,1,18,1,19,1,19,1,19,1,19,3,19,178,8,19,1,20,1,
        20,1,21,1,21,1,22,1,22,1,22,5,22,187,8,22,10,22,12,22,190,9,22,1,
        23,1,23,1,23,5,23,195,8,23,10,23,12,23,198,9,23,1,24,1,24,1,24,3,
        24,203,8,24,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,3,25,213,8,25,
        1,25,0,0,26,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,
        38,40,42,44,46,48,50,0,6,1,0,2,4,2,0,34,34,36,36,2,0,17,17,35,35,
        1,0,21,26,1,0,27,28,2,0,18,18,29,29,217,0,55,1,0,0,0,2,71,1,0,0,
        0,4,73,1,0,0,0,6,78,1,0,0,0,8,80,1,0,0,0,10,84,1,0,0,0,12,93,1,0,
        0,0,14,99,1,0,0,0,16,108,1,0,0,0,18,111,1,0,0,0,20,114,1,0,0,0,22,
        117,1,0,0,0,24,121,1,0,0,0,26,125,1,0,0,0,28,134,1,0,0,0,30,138,
        1,0,0,0,32,154,1,0,0,0,34,156,1,0,0,0,36,165,1,0,0,0,38,173,1,0,
        0,0,40,179,1,0,0,0,42,181,1,0,0,0,44,183,1,0,0,0,46,191,1,0,0,0,
        48,202,1,0,0,0,50,212,1,0,0,0,52,54,3,2,1,0,53,52,1,0,0,0,54,57,
        1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,56,58,1,0,0,0,57,55,1,0,0,0,
        58,59,5,0,0,1,59,1,1,0,0,0,60,72,3,4,2,0,61,72,3,8,4,0,62,72,3,10,
        5,0,63,72,3,12,6,0,64,72,3,16,8,0,65,72,3,18,9,0,66,72,3,20,10,0,
        67,72,3,22,11,0,68,72,3,24,12,0,69,72,3,28,14,0,70,72,3,34,17,0,
        71,60,1,0,0,0,71,61,1,0,0,0,71,62,1,0,0,0,71,63,1,0,0,0,71,64,1,
        0,0,0,71,65,1,0,0,0,71,66,1,0,0,0,71,67,1,0,0,0,71,68,1,0,0,0,71,
        69,1,0,0,0,71,70,1,0,0,0,72,3,1,0,0,0,73,74,3,6,3,0,74,75,5,36,0,
        0,75,76,5,1,0,0,76,77,3,42,21,0,77,5,1,0,0,0,78,79,7,0,0,0,79,7,
        1,0,0,0,80,81,5,36,0,0,81,82,5,1,0,0,82,83,3,42,21,0,83,9,1,0,0,
        0,84,85,5,5,0,0,85,86,5,6,0,0,86,87,3,38,19,0,87,88,5,7,0,0,88,91,
        3,14,7,0,89,90,5,8,0,0,90,92,3,14,7,0,91,89,1,0,0,0,91,92,1,0,0,
        0,92,11,1,0,0,0,93,94,5,9,0,0,94,95,5,6,0,0,95,96,3,38,19,0,96,97,
        5,7,0,0,97,98,3,14,7,0,98,13,1,0,0,0,99,103,5,10,0,0,100,102,3,2,
        1,0,101,100,1,0,0,0,102,105,1,0,0,0,103,101,1,0,0,0,103,104,1,0,
        0,0,104,106,1,0,0,0,105,103,1,0,0,0,106,107,5,11,0,0,107,15,1,0,
        0,0,108,109,5,12,0,0,109,110,3,42,21,0,110,17,1,0,0,0,111,112,5,
        13,0,0,112,113,7,1,0,0,113,19,1,0,0,0,114,115,5,14,0,0,115,116,3,
        42,21,0,116,21,1,0,0,0,117,118,5,15,0,0,118,119,5,16,0,0,119,120,
        7,2,0,0,120,23,1,0,0,0,121,122,5,32,0,0,122,123,5,1,0,0,123,124,
        3,26,13,0,124,25,1,0,0,0,125,127,5,6,0,0,126,128,3,30,15,0,127,126,
        1,0,0,0,128,129,1,0,0,0,129,127,1,0,0,0,129,130,1,0,0,0,130,131,
        1,0,0,0,131,132,5,7,0,0,132,27,1,0,0,0,133,135,3,30,15,0,134,133,
        1,0,0,0,135,136,1,0,0,0,136,134,1,0,0,0,136,137,1,0,0,0,137,29,1,
        0,0,0,138,141,3,32,16,0,139,140,5,18,0,0,140,142,3,42,21,0,141,139,
        1,0,0,0,141,142,1,0,0,0,142,31,1,0,0,0,143,155,5,30,0,0,144,155,
        5,31,0,0,145,155,5,32,0,0,146,148,5,6,0,0,147,149,3,30,15,0,148,
        147,1,0,0,0,149,150,1,0,0,0,150,148,1,0,0,0,150,151,1,0,0,0,151,
        152,1,0,0,0,152,153,5,7,0,0,153,155,1,0,0,0,154,143,1,0,0,0,154,
        144,1,0,0,0,154,145,1,0,0,0,154,146,1,0,0,0,155,33,1,0,0,0,156,157,
        5,19,0,0,157,159,5,10,0,0,158,160,3,36,18,0,159,158,1,0,0,0,160,
        161,1,0,0,0,161,159,1,0,0,0,161,162,1,0,0,0,162,163,1,0,0,0,163,
        164,5,11,0,0,164,35,1,0,0,0,165,166,5,20,0,0,166,167,5,36,0,0,167,
        168,5,10,0,0,168,169,3,18,9,0,169,170,3,20,10,0,170,171,3,28,14,
        0,171,172,5,11,0,0,172,37,1,0,0,0,173,177,3,42,21,0,174,175,3,40,
        20,0,175,176,3,42,21,0,176,178,1,0,0,0,177,174,1,0,0,0,177,178,1,
        0,0,0,178,39,1,0,0,0,179,180,7,3,0,0,180,41,1,0,0,0,181,182,3,44,
        22,0,182,43,1,0,0,0,183,188,3,46,23,0,184,185,7,4,0,0,185,187,3,
        46,23,0,186,184,1,0,0,0,187,190,1,0,0,0,188,186,1,0,0,0,188,189,
        1,0,0,0,189,45,1,0,0,0,190,188,1,0,0,0,191,196,3,48,24,0,192,193,
        7,5,0,0,193,195,3,48,24,0,194,192,1,0,0,0,195,198,1,0,0,0,196,194,
        1,0,0,0,196,197,1,0,0,0,197,47,1,0,0,0,198,196,1,0,0,0,199,200,7,
        4,0,0,200,203,3,48,24,0,201,203,3,50,25,0,202,199,1,0,0,0,202,201,
        1,0,0,0,203,49,1,0,0,0,204,213,5,34,0,0,205,213,5,33,0,0,206,213,
        5,35,0,0,207,213,5,36,0,0,208,209,5,6,0,0,209,210,3,42,21,0,210,
        211,5,7,0,0,211,213,1,0,0,0,212,204,1,0,0,0,212,205,1,0,0,0,212,
        206,1,0,0,0,212,207,1,0,0,0,212,208,1,0,0,0,213,51,1,0,0,0,15,55,
        71,91,103,129,136,141,150,154,161,177,188,196,202,212
    ]

class MusicLangParser ( Parser ):

    grammarFileName = "MusicLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'int'", "'float'", "'string'", 
                     "'if'", "'('", "')'", "'else'", "'while'", "'{'", "'}'", 
                     "'tempo'", "'instr'", "'vol'", "'use'", "'soundfont'", 
                     "'default'", "'*'", "'parallel'", "'track'", "'=='", 
                     "'!='", "'<'", "'>'", "'<='", "'>='", "'+'", "'-'", 
                     "'/'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "NOTE", "REST", "MUSIC_ID", 
                      "DECIMAL", "INT", "STRING", "ID", "COMMENT", "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_variableDeclaration = 2
    RULE_typeName = 3
    RULE_assignment = 4
    RULE_ifStatement = 5
    RULE_whileStatement = 6
    RULE_block = 7
    RULE_tempoStatement = 8
    RULE_instrumentStatement = 9
    RULE_volumeStatement = 10
    RULE_soundfontStatement = 11
    RULE_musicAssignment = 12
    RULE_musicSequence = 13
    RULE_musicPlayback = 14
    RULE_musicExpression = 15
    RULE_musicAtom = 16
    RULE_parallelStatement = 17
    RULE_trackDeclaration = 18
    RULE_condition = 19
    RULE_comparisonOperator = 20
    RULE_expression = 21
    RULE_additiveExpression = 22
    RULE_multiplicativeExpression = 23
    RULE_unaryExpression = 24
    RULE_primaryExpression = 25

    ruleNames =  [ "program", "statement", "variableDeclaration", "typeName", 
                   "assignment", "ifStatement", "whileStatement", "block", 
                   "tempoStatement", "instrumentStatement", "volumeStatement", 
                   "soundfontStatement", "musicAssignment", "musicSequence", 
                   "musicPlayback", "musicExpression", "musicAtom", "parallelStatement", 
                   "trackDeclaration", "condition", "comparisonOperator", 
                   "expression", "additiveExpression", "multiplicativeExpression", 
                   "unaryExpression", "primaryExpression" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    NOTE=30
    REST=31
    MUSIC_ID=32
    DECIMAL=33
    INT=34
    STRING=35
    ID=36
    COMMENT=37
    WS=38

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MusicLangParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.StatementContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.StatementContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MusicLangParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 76236255868) != 0):
                self.state = 52
                self.statement()
                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 58
            self.match(MusicLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def variableDeclaration(self):
            return self.getTypedRuleContext(MusicLangParser.VariableDeclarationContext,0)


        def assignment(self):
            return self.getTypedRuleContext(MusicLangParser.AssignmentContext,0)


        def ifStatement(self):
            return self.getTypedRuleContext(MusicLangParser.IfStatementContext,0)


        def whileStatement(self):
            return self.getTypedRuleContext(MusicLangParser.WhileStatementContext,0)


        def tempoStatement(self):
            return self.getTypedRuleContext(MusicLangParser.TempoStatementContext,0)


        def instrumentStatement(self):
            return self.getTypedRuleContext(MusicLangParser.InstrumentStatementContext,0)


        def volumeStatement(self):
            return self.getTypedRuleContext(MusicLangParser.VolumeStatementContext,0)


        def soundfontStatement(self):
            return self.getTypedRuleContext(MusicLangParser.SoundfontStatementContext,0)


        def musicAssignment(self):
            return self.getTypedRuleContext(MusicLangParser.MusicAssignmentContext,0)


        def musicPlayback(self):
            return self.getTypedRuleContext(MusicLangParser.MusicPlaybackContext,0)


        def parallelStatement(self):
            return self.getTypedRuleContext(MusicLangParser.ParallelStatementContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = MusicLangParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 71
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 60
                self.variableDeclaration()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 61
                self.assignment()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 62
                self.ifStatement()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 63
                self.whileStatement()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 64
                self.tempoStatement()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 65
                self.instrumentStatement()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 66
                self.volumeStatement()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 67
                self.soundfontStatement()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 68
                self.musicAssignment()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 69
                self.musicPlayback()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 70
                self.parallelStatement()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VariableDeclarationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def typeName(self):
            return self.getTypedRuleContext(MusicLangParser.TypeNameContext,0)


        def ID(self):
            return self.getToken(MusicLangParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_variableDeclaration

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariableDeclaration" ):
                return visitor.visitVariableDeclaration(self)
            else:
                return visitor.visitChildren(self)




    def variableDeclaration(self):

        localctx = MusicLangParser.VariableDeclarationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_variableDeclaration)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self.typeName()
            self.state = 74
            self.match(MusicLangParser.ID)
            self.state = 75
            self.match(MusicLangParser.T__0)
            self.state = 76
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MusicLangParser.RULE_typeName

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypeName" ):
                return visitor.visitTypeName(self)
            else:
                return visitor.visitChildren(self)




    def typeName(self):

        localctx = MusicLangParser.TypeNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_typeName)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 78
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 28) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MusicLangParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_assignment

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignment" ):
                return visitor.visitAssignment(self)
            else:
                return visitor.visitChildren(self)




    def assignment(self):

        localctx = MusicLangParser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_assignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 80
            self.match(MusicLangParser.ID)
            self.state = 81
            self.match(MusicLangParser.T__0)
            self.state = 82
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def condition(self):
            return self.getTypedRuleContext(MusicLangParser.ConditionContext,0)


        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.BlockContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.BlockContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_ifStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStatement" ):
                return visitor.visitIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def ifStatement(self):

        localctx = MusicLangParser.IfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_ifStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            self.match(MusicLangParser.T__4)
            self.state = 85
            self.match(MusicLangParser.T__5)
            self.state = 86
            self.condition()
            self.state = 87
            self.match(MusicLangParser.T__6)
            self.state = 88
            self.block()
            self.state = 91
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==8:
                self.state = 89
                self.match(MusicLangParser.T__7)
                self.state = 90
                self.block()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def condition(self):
            return self.getTypedRuleContext(MusicLangParser.ConditionContext,0)


        def block(self):
            return self.getTypedRuleContext(MusicLangParser.BlockContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_whileStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStatement" ):
                return visitor.visitWhileStatement(self)
            else:
                return visitor.visitChildren(self)




    def whileStatement(self):

        localctx = MusicLangParser.WhileStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_whileStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 93
            self.match(MusicLangParser.T__8)
            self.state = 94
            self.match(MusicLangParser.T__5)
            self.state = 95
            self.condition()
            self.state = 96
            self.match(MusicLangParser.T__6)
            self.state = 97
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.StatementContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.StatementContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_block

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = MusicLangParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 99
            self.match(MusicLangParser.T__9)
            self.state = 103
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 76236255868) != 0):
                self.state = 100
                self.statement()
                self.state = 105
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 106
            self.match(MusicLangParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TempoStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_tempoStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTempoStatement" ):
                return visitor.visitTempoStatement(self)
            else:
                return visitor.visitChildren(self)




    def tempoStatement(self):

        localctx = MusicLangParser.TempoStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_tempoStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            self.match(MusicLangParser.T__11)
            self.state = 109
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrumentStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MusicLangParser.ID, 0)

        def INT(self):
            return self.getToken(MusicLangParser.INT, 0)

        def getRuleIndex(self):
            return MusicLangParser.RULE_instrumentStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrumentStatement" ):
                return visitor.visitInstrumentStatement(self)
            else:
                return visitor.visitChildren(self)




    def instrumentStatement(self):

        localctx = MusicLangParser.InstrumentStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_instrumentStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 111
            self.match(MusicLangParser.T__12)
            self.state = 112
            _la = self._input.LA(1)
            if not(_la==34 or _la==36):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VolumeStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_volumeStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVolumeStatement" ):
                return visitor.visitVolumeStatement(self)
            else:
                return visitor.visitChildren(self)




    def volumeStatement(self):

        localctx = MusicLangParser.VolumeStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_volumeStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 114
            self.match(MusicLangParser.T__13)
            self.state = 115
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SoundfontStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(MusicLangParser.STRING, 0)

        def getRuleIndex(self):
            return MusicLangParser.RULE_soundfontStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSoundfontStatement" ):
                return visitor.visitSoundfontStatement(self)
            else:
                return visitor.visitChildren(self)




    def soundfontStatement(self):

        localctx = MusicLangParser.SoundfontStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_soundfontStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 117
            self.match(MusicLangParser.T__14)
            self.state = 118
            self.match(MusicLangParser.T__15)
            self.state = 119
            _la = self._input.LA(1)
            if not(_la==17 or _la==35):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MusicAssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MUSIC_ID(self):
            return self.getToken(MusicLangParser.MUSIC_ID, 0)

        def musicSequence(self):
            return self.getTypedRuleContext(MusicLangParser.MusicSequenceContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_musicAssignment

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMusicAssignment" ):
                return visitor.visitMusicAssignment(self)
            else:
                return visitor.visitChildren(self)




    def musicAssignment(self):

        localctx = MusicLangParser.MusicAssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_musicAssignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            self.match(MusicLangParser.MUSIC_ID)
            self.state = 122
            self.match(MusicLangParser.T__0)
            self.state = 123
            self.musicSequence()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MusicSequenceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def musicExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.MusicExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.MusicExpressionContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_musicSequence

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMusicSequence" ):
                return visitor.visitMusicSequence(self)
            else:
                return visitor.visitChildren(self)




    def musicSequence(self):

        localctx = MusicLangParser.MusicSequenceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_musicSequence)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            self.match(MusicLangParser.T__5)
            self.state = 127 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 126
                self.musicExpression()
                self.state = 129 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 7516192832) != 0)):
                    break

            self.state = 131
            self.match(MusicLangParser.T__6)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MusicPlaybackContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def musicExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.MusicExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.MusicExpressionContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_musicPlayback

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMusicPlayback" ):
                return visitor.visitMusicPlayback(self)
            else:
                return visitor.visitChildren(self)




    def musicPlayback(self):

        localctx = MusicLangParser.MusicPlaybackContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_musicPlayback)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 133
                    self.musicExpression()

                else:
                    raise NoViableAltException(self)
                self.state = 136 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MusicExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def musicAtom(self):
            return self.getTypedRuleContext(MusicLangParser.MusicAtomContext,0)


        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_musicExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMusicExpression" ):
                return visitor.visitMusicExpression(self)
            else:
                return visitor.visitChildren(self)




    def musicExpression(self):

        localctx = MusicLangParser.MusicExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_musicExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 138
            self.musicAtom()
            self.state = 141
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==18:
                self.state = 139
                self.match(MusicLangParser.T__17)
                self.state = 140
                self.expression()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MusicAtomContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOTE(self):
            return self.getToken(MusicLangParser.NOTE, 0)

        def REST(self):
            return self.getToken(MusicLangParser.REST, 0)

        def MUSIC_ID(self):
            return self.getToken(MusicLangParser.MUSIC_ID, 0)

        def musicExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.MusicExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.MusicExpressionContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_musicAtom

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMusicAtom" ):
                return visitor.visitMusicAtom(self)
            else:
                return visitor.visitChildren(self)




    def musicAtom(self):

        localctx = MusicLangParser.MusicAtomContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_musicAtom)
        self._la = 0 # Token type
        try:
            self.state = 154
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [30]:
                self.enterOuterAlt(localctx, 1)
                self.state = 143
                self.match(MusicLangParser.NOTE)
                pass
            elif token in [31]:
                self.enterOuterAlt(localctx, 2)
                self.state = 144
                self.match(MusicLangParser.REST)
                pass
            elif token in [32]:
                self.enterOuterAlt(localctx, 3)
                self.state = 145
                self.match(MusicLangParser.MUSIC_ID)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 4)
                self.state = 146
                self.match(MusicLangParser.T__5)
                self.state = 148 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 147
                    self.musicExpression()
                    self.state = 150 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 7516192832) != 0)):
                        break

                self.state = 152
                self.match(MusicLangParser.T__6)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParallelStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def trackDeclaration(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.TrackDeclarationContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.TrackDeclarationContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_parallelStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParallelStatement" ):
                return visitor.visitParallelStatement(self)
            else:
                return visitor.visitChildren(self)




    def parallelStatement(self):

        localctx = MusicLangParser.ParallelStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_parallelStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 156
            self.match(MusicLangParser.T__18)
            self.state = 157
            self.match(MusicLangParser.T__9)
            self.state = 159 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 158
                self.trackDeclaration()
                self.state = 161 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==20):
                    break

            self.state = 163
            self.match(MusicLangParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TrackDeclarationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MusicLangParser.ID, 0)

        def instrumentStatement(self):
            return self.getTypedRuleContext(MusicLangParser.InstrumentStatementContext,0)


        def volumeStatement(self):
            return self.getTypedRuleContext(MusicLangParser.VolumeStatementContext,0)


        def musicPlayback(self):
            return self.getTypedRuleContext(MusicLangParser.MusicPlaybackContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_trackDeclaration

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTrackDeclaration" ):
                return visitor.visitTrackDeclaration(self)
            else:
                return visitor.visitChildren(self)




    def trackDeclaration(self):

        localctx = MusicLangParser.TrackDeclarationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_trackDeclaration)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 165
            self.match(MusicLangParser.T__19)
            self.state = 166
            self.match(MusicLangParser.ID)
            self.state = 167
            self.match(MusicLangParser.T__9)
            self.state = 168
            self.instrumentStatement()
            self.state = 169
            self.volumeStatement()
            self.state = 170
            self.musicPlayback()
            self.state = 171
            self.match(MusicLangParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.ExpressionContext,i)


        def comparisonOperator(self):
            return self.getTypedRuleContext(MusicLangParser.ComparisonOperatorContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_condition

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondition" ):
                return visitor.visitCondition(self)
            else:
                return visitor.visitChildren(self)




    def condition(self):

        localctx = MusicLangParser.ConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_condition)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 173
            self.expression()
            self.state = 177
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 132120576) != 0):
                self.state = 174
                self.comparisonOperator()
                self.state = 175
                self.expression()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MusicLangParser.RULE_comparisonOperator

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparisonOperator" ):
                return visitor.visitComparisonOperator(self)
            else:
                return visitor.visitChildren(self)




    def comparisonOperator(self):

        localctx = MusicLangParser.ComparisonOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_comparisonOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 132120576) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def additiveExpression(self):
            return self.getTypedRuleContext(MusicLangParser.AdditiveExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_expression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = MusicLangParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 181
            self.additiveExpression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AdditiveExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def multiplicativeExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.MultiplicativeExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.MultiplicativeExpressionContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_additiveExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAdditiveExpression" ):
                return visitor.visitAdditiveExpression(self)
            else:
                return visitor.visitChildren(self)




    def additiveExpression(self):

        localctx = MusicLangParser.AdditiveExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_additiveExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 183
            self.multiplicativeExpression()
            self.state = 188
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==27 or _la==28:
                self.state = 184
                _la = self._input.LA(1)
                if not(_la==27 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 185
                self.multiplicativeExpression()
                self.state = 190
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultiplicativeExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.UnaryExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.UnaryExpressionContext,i)


        def getRuleIndex(self):
            return MusicLangParser.RULE_multiplicativeExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplicativeExpression" ):
                return visitor.visitMultiplicativeExpression(self)
            else:
                return visitor.visitChildren(self)




    def multiplicativeExpression(self):

        localctx = MusicLangParser.MultiplicativeExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_multiplicativeExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 191
            self.unaryExpression()
            self.state = 196
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==18 or _la==29:
                self.state = 192
                _la = self._input.LA(1)
                if not(_la==18 or _la==29):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 193
                self.unaryExpression()
                self.state = 198
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpression(self):
            return self.getTypedRuleContext(MusicLangParser.UnaryExpressionContext,0)


        def primaryExpression(self):
            return self.getTypedRuleContext(MusicLangParser.PrimaryExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_unaryExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpression" ):
                return visitor.visitUnaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def unaryExpression(self):

        localctx = MusicLangParser.UnaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_unaryExpression)
        self._la = 0 # Token type
        try:
            self.state = 202
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27, 28]:
                self.enterOuterAlt(localctx, 1)
                self.state = 199
                _la = self._input.LA(1)
                if not(_la==27 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 200
                self.unaryExpression()
                pass
            elif token in [6, 33, 34, 35, 36]:
                self.enterOuterAlt(localctx, 2)
                self.state = 201
                self.primaryExpression()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(MusicLangParser.INT, 0)

        def DECIMAL(self):
            return self.getToken(MusicLangParser.DECIMAL, 0)

        def STRING(self):
            return self.getToken(MusicLangParser.STRING, 0)

        def ID(self):
            return self.getToken(MusicLangParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(MusicLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return MusicLangParser.RULE_primaryExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaryExpression" ):
                return visitor.visitPrimaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def primaryExpression(self):

        localctx = MusicLangParser.PrimaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_primaryExpression)
        try:
            self.state = 212
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [34]:
                self.enterOuterAlt(localctx, 1)
                self.state = 204
                self.match(MusicLangParser.INT)
                pass
            elif token in [33]:
                self.enterOuterAlt(localctx, 2)
                self.state = 205
                self.match(MusicLangParser.DECIMAL)
                pass
            elif token in [35]:
                self.enterOuterAlt(localctx, 3)
                self.state = 206
                self.match(MusicLangParser.STRING)
                pass
            elif token in [36]:
                self.enterOuterAlt(localctx, 4)
                self.state = 207
                self.match(MusicLangParser.ID)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 5)
                self.state = 208
                self.match(MusicLangParser.T__5)
                self.state = 209
                self.expression()
                self.state = 210
                self.match(MusicLangParser.T__6)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





