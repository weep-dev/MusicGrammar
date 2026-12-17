grammar MusicLang;

program
    : statement* EOF
    ;

statement
    : variableDeclaration
    | assignment
    | ifStatement
    | whileStatement
    | tempoStatement
    | instrumentStatement
    | volumeStatement
    | soundfontStatement
    | musicAssignment
    | musicPlayback
    | parallelStatement
    ;

// Declaração e atribuição de variáveis
variableDeclaration
    : typeName ID '=' expression
    ;

typeName
    : 'int'
    | 'float'
    | 'string'
    ;

assignment
    : ID '=' expression
    ;

// Controle de fluxo
ifStatement
    : 'if' '(' condition ')' block ('else' block)?
    ;

whileStatement
    : 'while' '(' condition ')' block
    ;

block
    : '{' statement* '}'
    ;

// Configurações musicais
tempoStatement
    : 'tempo' expression
    ;

instrumentStatement
    : 'instr' (ID | INT)
    ;

volumeStatement
    : 'vol' expression
    ;

soundfontStatement
    : 'use' 'soundfont' (STRING | 'default')
    ;

// Variáveis musicais
musicAssignment
    : MUSIC_ID '=' musicSequence
    ;

musicSequence
    : '(' musicExpression+ ')'
    ;

musicPlayback
    : musicExpression+
    ;

musicExpression
    : musicAtom ('*' expression)?
    ;

musicAtom
    : NOTE
    | REST
    | MUSIC_ID
    | '(' musicExpression+ ')'
    ;

// Execução paralela de sequências
parallelStatement
    : 'parallel' '{' trackDeclaration+ '}'
    ;

trackDeclaration
    : 'track' ID '{'
        instrumentStatement
        volumeStatement
        musicPlayback
      '}'
    ;

// Expressões e operações
condition
    : expression (comparisonOperator expression)?
    ;

comparisonOperator
    : '=='
    | '!='
    | '<'
    | '>'
    | '<='
    | '>='
    ;

expression
    : additiveExpression
    ;

additiveExpression
    : multiplicativeExpression (('+' | '-') multiplicativeExpression)*
    ;

multiplicativeExpression
    : unaryExpression (('*' | '/') unaryExpression)*
    ;

unaryExpression
    : ('+' | '-') unaryExpression
    | primaryExpression
    ;

primaryExpression
    : INT
    | DECIMAL
    | STRING
    | ID
    | '(' expression ')'
    ;

// Lexer
// NOTE precisa vir antes de ID para reconhecer notas corretamente.
NOTE
    : [A-G] [#b]? [0-9]? (':' [0-9]+ ('.' [0-9]+)?)?
    ;

REST
    : 'R' (':' [0-9]+ ('.' [0-9]+)?)?
    ;

MUSIC_ID
    : '$' [a-zA-Z_] [a-zA-Z0-9_]*
    ;

DECIMAL
    : [0-9]+ '.' [0-9]+
    ;

INT
    : [0-9]+
    ;

STRING
    : '"' (~["\\] | '\\' .)* '"'
    ;

ID
    : [a-zA-Z_] [a-zA-Z0-9_]*
    ;

COMMENT
    : '//' ~[\r\n]* -> skip
    ;

WS
    : [ \t\r\n]+ -> skip
    ;
