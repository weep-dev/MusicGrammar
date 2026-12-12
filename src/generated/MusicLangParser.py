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
        4,1,37,205,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,1,0,5,0,52,8,0,10,0,
        12,0,55,9,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        3,1,70,8,1,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,4,1,4,1,4,1,4,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,3,5,90,8,5,1,6,1,6,1,6,1,6,1,6,1,6,1,7,1,7,5,7,
        100,8,7,10,7,12,7,103,9,7,1,7,1,7,1,8,1,8,1,8,1,9,1,9,1,9,1,10,1,
        10,1,10,1,11,1,11,1,11,1,11,1,12,1,12,1,12,1,12,1,13,1,13,4,13,126,
        8,13,11,13,12,13,127,1,13,1,13,1,14,4,14,133,8,14,11,14,12,14,134,
        1,15,1,15,1,15,3,15,140,8,15,1,16,1,16,1,16,1,16,1,16,4,16,147,8,
        16,11,16,12,16,148,1,16,1,16,3,16,153,8,16,1,17,1,17,1,17,4,17,158,
        8,17,11,17,12,17,159,1,17,1,17,1,18,1,18,1,18,1,18,3,18,168,8,18,
        1,19,1,19,1,20,1,20,1,21,1,21,1,21,5,21,177,8,21,10,21,12,21,180,
        9,21,1,22,1,22,1,22,5,22,185,8,22,10,22,12,22,188,9,22,1,23,1,23,
        1,23,3,23,193,8,23,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,
        203,8,24,1,24,0,0,25,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,
        32,34,36,38,40,42,44,46,48,0,6,1,0,2,4,2,0,33,33,35,35,2,0,17,17,
        34,34,1,0,20,25,1,0,26,27,2,0,18,18,28,28,208,0,53,1,0,0,0,2,69,
        1,0,0,0,4,71,1,0,0,0,6,76,1,0,0,0,8,78,1,0,0,0,10,82,1,0,0,0,12,
        91,1,0,0,0,14,97,1,0,0,0,16,106,1,0,0,0,18,109,1,0,0,0,20,112,1,
        0,0,0,22,115,1,0,0,0,24,119,1,0,0,0,26,123,1,0,0,0,28,132,1,0,0,
        0,30,136,1,0,0,0,32,152,1,0,0,0,34,154,1,0,0,0,36,163,1,0,0,0,38,
        169,1,0,0,0,40,171,1,0,0,0,42,173,1,0,0,0,44,181,1,0,0,0,46,192,
        1,0,0,0,48,202,1,0,0,0,50,52,3,2,1,0,51,50,1,0,0,0,52,55,1,0,0,0,
        53,51,1,0,0,0,53,54,1,0,0,0,54,56,1,0,0,0,55,53,1,0,0,0,56,57,5,
        0,0,1,57,1,1,0,0,0,58,70,3,4,2,0,59,70,3,8,4,0,60,70,3,10,5,0,61,
        70,3,12,6,0,62,70,3,16,8,0,63,70,3,18,9,0,64,70,3,20,10,0,65,70,
        3,22,11,0,66,70,3,24,12,0,67,70,3,28,14,0,68,70,3,34,17,0,69,58,
        1,0,0,0,69,59,1,0,0,0,69,60,1,0,0,0,69,61,1,0,0,0,69,62,1,0,0,0,
        69,63,1,0,0,0,69,64,1,0,0,0,69,65,1,0,0,0,69,66,1,0,0,0,69,67,1,
        0,0,0,69,68,1,0,0,0,70,3,1,0,0,0,71,72,3,6,3,0,72,73,5,35,0,0,73,
        74,5,1,0,0,74,75,3,40,20,0,75,5,1,0,0,0,76,77,7,0,0,0,77,7,1,0,0,
        0,78,79,5,35,0,0,79,80,5,1,0,0,80,81,3,40,20,0,81,9,1,0,0,0,82,83,
        5,5,0,0,83,84,5,6,0,0,84,85,3,36,18,0,85,86,5,7,0,0,86,89,3,14,7,
        0,87,88,5,8,0,0,88,90,3,14,7,0,89,87,1,0,0,0,89,90,1,0,0,0,90,11,
        1,0,0,0,91,92,5,9,0,0,92,93,5,6,0,0,93,94,3,36,18,0,94,95,5,7,0,
        0,95,96,3,14,7,0,96,13,1,0,0,0,97,101,5,10,0,0,98,100,3,2,1,0,99,
        98,1,0,0,0,100,103,1,0,0,0,101,99,1,0,0,0,101,102,1,0,0,0,102,104,
        1,0,0,0,103,101,1,0,0,0,104,105,5,11,0,0,105,15,1,0,0,0,106,107,
        5,12,0,0,107,108,3,40,20,0,108,17,1,0,0,0,109,110,5,13,0,0,110,111,
        7,1,0,0,111,19,1,0,0,0,112,113,5,14,0,0,113,114,3,40,20,0,114,21,
        1,0,0,0,115,116,5,15,0,0,116,117,5,16,0,0,117,118,7,2,0,0,118,23,
        1,0,0,0,119,120,5,31,0,0,120,121,5,1,0,0,121,122,3,26,13,0,122,25,
        1,0,0,0,123,125,5,6,0,0,124,126,3,30,15,0,125,124,1,0,0,0,126,127,
        1,0,0,0,127,125,1,0,0,0,127,128,1,0,0,0,128,129,1,0,0,0,129,130,
        5,7,0,0,130,27,1,0,0,0,131,133,3,30,15,0,132,131,1,0,0,0,133,134,
        1,0,0,0,134,132,1,0,0,0,134,135,1,0,0,0,135,29,1,0,0,0,136,139,3,
        32,16,0,137,138,5,18,0,0,138,140,3,40,20,0,139,137,1,0,0,0,139,140,
        1,0,0,0,140,31,1,0,0,0,141,153,5,29,0,0,142,153,5,30,0,0,143,153,
        5,31,0,0,144,146,5,6,0,0,145,147,3,30,15,0,146,145,1,0,0,0,147,148,
        1,0,0,0,148,146,1,0,0,0,148,149,1,0,0,0,149,150,1,0,0,0,150,151,
        5,7,0,0,151,153,1,0,0,0,152,141,1,0,0,0,152,142,1,0,0,0,152,143,
        1,0,0,0,152,144,1,0,0,0,153,33,1,0,0,0,154,155,5,19,0,0,155,157,
        5,10,0,0,156,158,3,30,15,0,157,156,1,0,0,0,158,159,1,0,0,0,159,157,
        1,0,0,0,159,160,1,0,0,0,160,161,1,0,0,0,161,162,5,11,0,0,162,35,
        1,0,0,0,163,167,3,40,20,0,164,165,3,38,19,0,165,166,3,40,20,0,166,
        168,1,0,0,0,167,164,1,0,0,0,167,168,1,0,0,0,168,37,1,0,0,0,169,170,
        7,3,0,0,170,39,1,0,0,0,171,172,3,42,21,0,172,41,1,0,0,0,173,178,
        3,44,22,0,174,175,7,4,0,0,175,177,3,44,22,0,176,174,1,0,0,0,177,
        180,1,0,0,0,178,176,1,0,0,0,178,179,1,0,0,0,179,43,1,0,0,0,180,178,
        1,0,0,0,181,186,3,46,23,0,182,183,7,5,0,0,183,185,3,46,23,0,184,
        182,1,0,0,0,185,188,1,0,0,0,186,184,1,0,0,0,186,187,1,0,0,0,187,
        45,1,0,0,0,188,186,1,0,0,0,189,190,7,4,0,0,190,193,3,46,23,0,191,
        193,3,48,24,0,192,189,1,0,0,0,192,191,1,0,0,0,193,47,1,0,0,0,194,
        203,5,33,0,0,195,203,5,32,0,0,196,203,5,34,0,0,197,203,5,35,0,0,
        198,199,5,6,0,0,199,200,3,40,20,0,200,201,5,7,0,0,201,203,1,0,0,
        0,202,194,1,0,0,0,202,195,1,0,0,0,202,196,1,0,0,0,202,197,1,0,0,
        0,202,198,1,0,0,0,203,49,1,0,0,0,15,53,69,89,101,127,134,139,148,
        152,159,167,178,186,192,202
    ]

class MusicLangParser ( Parser ):

    grammarFileName = "MusicLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'int'", "'float'", "'string'", 
                     "'if'", "'('", "')'", "'else'", "'while'", "'{'", "'}'", 
                     "'tempo'", "'instr'", "'vol'", "'use'", "'soundfont'", 
                     "'default'", "'*'", "'parallel'", "'=='", "'!='", "'<'", 
                     "'>'", "'<='", "'>='", "'+'", "'-'", "'/'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "NOTE", "REST", "MUSIC_ID", "DECIMAL", 
                      "INT", "STRING", "ID", "COMMENT", "WS" ]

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
    RULE_condition = 18
    RULE_comparisonOperator = 19
    RULE_expression = 20
    RULE_additiveExpression = 21
    RULE_multiplicativeExpression = 22
    RULE_unaryExpression = 23
    RULE_primaryExpression = 24

    ruleNames =  [ "program", "statement", "variableDeclaration", "typeName", 
                   "assignment", "ifStatement", "whileStatement", "block", 
                   "tempoStatement", "instrumentStatement", "volumeStatement", 
                   "soundfontStatement", "musicAssignment", "musicSequence", 
                   "musicPlayback", "musicExpression", "musicAtom", "parallelStatement", 
                   "condition", "comparisonOperator", "expression", "additiveExpression", 
                   "multiplicativeExpression", "unaryExpression", "primaryExpression" ]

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
    NOTE=29
    REST=30
    MUSIC_ID=31
    DECIMAL=32
    INT=33
    STRING=34
    ID=35
    COMMENT=36
    WS=37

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
            self.state = 53
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 38118421116) != 0):
                self.state = 50
                self.statement()
                self.state = 55
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 56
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
            self.state = 69
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 58
                self.variableDeclaration()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 59
                self.assignment()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 60
                self.ifStatement()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 61
                self.whileStatement()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 62
                self.tempoStatement()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 63
                self.instrumentStatement()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 64
                self.volumeStatement()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 65
                self.soundfontStatement()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 66
                self.musicAssignment()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 67
                self.musicPlayback()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 68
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
            self.state = 71
            self.typeName()
            self.state = 72
            self.match(MusicLangParser.ID)
            self.state = 73
            self.match(MusicLangParser.T__0)
            self.state = 74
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
            self.state = 76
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
            self.state = 78
            self.match(MusicLangParser.ID)
            self.state = 79
            self.match(MusicLangParser.T__0)
            self.state = 80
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
            self.state = 82
            self.match(MusicLangParser.T__4)
            self.state = 83
            self.match(MusicLangParser.T__5)
            self.state = 84
            self.condition()
            self.state = 85
            self.match(MusicLangParser.T__6)
            self.state = 86
            self.block()
            self.state = 89
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==8:
                self.state = 87
                self.match(MusicLangParser.T__7)
                self.state = 88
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
            self.state = 91
            self.match(MusicLangParser.T__8)
            self.state = 92
            self.match(MusicLangParser.T__5)
            self.state = 93
            self.condition()
            self.state = 94
            self.match(MusicLangParser.T__6)
            self.state = 95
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
            self.state = 97
            self.match(MusicLangParser.T__9)
            self.state = 101
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 38118421116) != 0):
                self.state = 98
                self.statement()
                self.state = 103
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 104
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
            self.state = 106
            self.match(MusicLangParser.T__11)
            self.state = 107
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
            self.state = 109
            self.match(MusicLangParser.T__12)
            self.state = 110
            _la = self._input.LA(1)
            if not(_la==33 or _la==35):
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
            self.state = 112
            self.match(MusicLangParser.T__13)
            self.state = 113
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
            self.state = 115
            self.match(MusicLangParser.T__14)
            self.state = 116
            self.match(MusicLangParser.T__15)
            self.state = 117
            _la = self._input.LA(1)
            if not(_la==17 or _la==34):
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
            self.state = 119
            self.match(MusicLangParser.MUSIC_ID)
            self.state = 120
            self.match(MusicLangParser.T__0)
            self.state = 121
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
            self.state = 123
            self.match(MusicLangParser.T__5)
            self.state = 125 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 124
                self.musicExpression()
                self.state = 127 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096448) != 0)):
                    break

            self.state = 129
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
            self.state = 132 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 131
                    self.musicExpression()

                else:
                    raise NoViableAltException(self)
                self.state = 134 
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
            self.state = 136
            self.musicAtom()
            self.state = 139
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==18:
                self.state = 137
                self.match(MusicLangParser.T__17)
                self.state = 138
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
            self.state = 152
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [29]:
                self.enterOuterAlt(localctx, 1)
                self.state = 141
                self.match(MusicLangParser.NOTE)
                pass
            elif token in [30]:
                self.enterOuterAlt(localctx, 2)
                self.state = 142
                self.match(MusicLangParser.REST)
                pass
            elif token in [31]:
                self.enterOuterAlt(localctx, 3)
                self.state = 143
                self.match(MusicLangParser.MUSIC_ID)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 4)
                self.state = 144
                self.match(MusicLangParser.T__5)
                self.state = 146 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 145
                    self.musicExpression()
                    self.state = 148 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096448) != 0)):
                        break

                self.state = 150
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

        def musicExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicLangParser.MusicExpressionContext)
            else:
                return self.getTypedRuleContext(MusicLangParser.MusicExpressionContext,i)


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
            self.state = 154
            self.match(MusicLangParser.T__18)
            self.state = 155
            self.match(MusicLangParser.T__9)
            self.state = 157 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 156
                self.musicExpression()
                self.state = 159 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096448) != 0)):
                    break

            self.state = 161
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
        self.enterRule(localctx, 36, self.RULE_condition)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 163
            self.expression()
            self.state = 167
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 66060288) != 0):
                self.state = 164
                self.comparisonOperator()
                self.state = 165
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
        self.enterRule(localctx, 38, self.RULE_comparisonOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 169
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 66060288) != 0)):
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
        self.enterRule(localctx, 40, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 171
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
        self.enterRule(localctx, 42, self.RULE_additiveExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 173
            self.multiplicativeExpression()
            self.state = 178
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==26 or _la==27:
                self.state = 174
                _la = self._input.LA(1)
                if not(_la==26 or _la==27):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 175
                self.multiplicativeExpression()
                self.state = 180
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
        self.enterRule(localctx, 44, self.RULE_multiplicativeExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 181
            self.unaryExpression()
            self.state = 186
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==18 or _la==28:
                self.state = 182
                _la = self._input.LA(1)
                if not(_la==18 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 183
                self.unaryExpression()
                self.state = 188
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
        self.enterRule(localctx, 46, self.RULE_unaryExpression)
        self._la = 0 # Token type
        try:
            self.state = 192
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [26, 27]:
                self.enterOuterAlt(localctx, 1)
                self.state = 189
                _la = self._input.LA(1)
                if not(_la==26 or _la==27):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 190
                self.unaryExpression()
                pass
            elif token in [6, 32, 33, 34, 35]:
                self.enterOuterAlt(localctx, 2)
                self.state = 191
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
        self.enterRule(localctx, 48, self.RULE_primaryExpression)
        try:
            self.state = 202
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [33]:
                self.enterOuterAlt(localctx, 1)
                self.state = 194
                self.match(MusicLangParser.INT)
                pass
            elif token in [32]:
                self.enterOuterAlt(localctx, 2)
                self.state = 195
                self.match(MusicLangParser.DECIMAL)
                pass
            elif token in [34]:
                self.enterOuterAlt(localctx, 3)
                self.state = 196
                self.match(MusicLangParser.STRING)
                pass
            elif token in [35]:
                self.enterOuterAlt(localctx, 4)
                self.state = 197
                self.match(MusicLangParser.ID)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 5)
                self.state = 198
                self.match(MusicLangParser.T__5)
                self.state = 199
                self.expression()
                self.state = 200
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





