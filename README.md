# MusicLang 🎵

**MusicLang** é uma Linguagem de Domínio Específico (DSL — *Domain-Specific Language*) desenvolvida para representar, organizar e reproduzir sequências musicais por meio de uma sintaxe simples.

O projeto implementa um compilador/interpretador utilizando **ANTLR 4 e Python**, passando pelas etapas de análise léxica, análise sintática, construção da Árvore Sintática Abstrata (AST), análise semântica e execução.

A linguagem permite escrever melodias, definir instrumentos, controlar o andamento e o volume, armazenar sequências musicais em variáveis, repetir trechos e utilizar estruturas de controle.

Além da execução, o projeto permite exportar as composições para arquivos MIDI e WAV, utilizando instrumentos virtuais por meio de SoundFonts.

---

## 📑 Sumário

- [1. Objetivos](#1-objetivos)
- [2. Tecnologias utilizadas](#2-tecnologias-utilizadas)
- [3. Estrutura do projeto](#3-estrutura-do-projeto)
- [4. Instalação](#4-instalação)
- [5. Como funciona o compilador](#5-como-funciona-o-compilador)
- [6. Estrutura da linguagem](#6-estrutura-da-linguagem)
- [7. Gramática da MusicLang](#7-gramática-da-musiclang)
- [8. Regras e convenções musicais](#8-regras-e-convenções-musicais)
- [9. Variáveis e expressões](#9-variáveis-e-expressões)
- [10. Estruturas de controle](#10-estruturas-de-controle)
- [11. Recursos musicais](#11-recursos-musicais)
- [12. Exemplo completo](#12-exemplo-completo)
- [13. Executando arquivos .music](#13-executando-arquivos-music)
- [14. Exportação de áudio](#14-exportação-de-áudio)
- [15. Interface gráfica](#15-interface-gráfica)
- [16. Extensão para Visual Studio Code](#16-extensão-para-visual-studio-code)
- [17. Regras semânticas e validações](#17-regras-semânticas-e-validações)
- [18. Testes](#18-testes)
- [19. Limitações atuais](#19-limitações-atuais)
- [20. Autoria](#20-autoria)

---

# 1. Objetivos

O principal objetivo da MusicLang é oferecer uma maneira simples de descrever músicas por meio de código, aproximando conceitos de programação dos elementos fundamentais da teoria musical.

Em vez de utilizar uma partitura tradicional, o programador pode representar uma melodia utilizando notas, oitavas e durações.

Exemplo:

```music
tempo 120
instr piano
vol 80

$melodia = (C4:1 D4:1 E4:1 F4:2)

$melodia
```

Nesse exemplo:

- O andamento é configurado para 120 BPM.
- O instrumento selecionado é piano.
- O volume é definido em 80%.
- Uma sequência musical é armazenada na variável `$melodia`.
- A sequência é executada ao ser chamada.

## Objetivos específicos

- Criar uma gramática própria utilizando ANTLR.
- Implementar análise léxica e sintática.
- Construir uma Árvore Sintática Abstrata (AST).
- Implementar uma tabela de símbolos e análise semântica.
- Desenvolver um interpretador para executar a AST.
- Representar notas e sequências musicais por meio de estruturas de dados.
- Gerar eventos musicais com informações de frequência, duração, instrumento e tempo.
- Exportar composições para MIDI e WAV.
- Disponibilizar uma interface gráfica para visualizar a AST e acompanhar a reprodução.

---

# 2. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python 3.12 | Implementação do compilador e interpretador |
| ANTLR 4.13.2 | Geração do lexer, parser e visitor |
| Java | Execução do gerador ANTLR |
| Tkinter | Interface gráfica |
| Pygame | Reprodução de áudio |
| Pretty MIDI | Geração e manipulação de arquivos MIDI |
| FluidSynth | Síntese de instrumentos musicais |
| SoundFont (.sf2) | Banco de timbres dos instrumentos |

## Principais dependências Python

- `antlr4-python3-runtime==4.13.2`
- `pretty_midi`
- `pygame==2.6.1`

O Tkinter é utilizado para a interface gráfica e normalmente já acompanha a instalação do Python no Windows.

---

# 3. Estrutura do projeto

A estrutura principal do projeto é organizada da seguinte maneira:

```text
MusicGrammar/
│
├── .venv/
│
├── tools/
│   ├── antlr-4.13.2-complete.jar
│   └── fluidsynth/
│       └── fluidsynth-v2.6.3-win10-x64-cpp11/
│           └── bin/
│               └── fluidsynth.exe
│
├── assets/
│   └── soundfonts/
│       └── GeneralUser-GS.sf2
│
├── grammar/
│   └── MusicLang.g4
│
├── src/
│   ├── generated/
│   │   ├── MusicLangLexer.py
│   │   ├── MusicLangParser.py
│   │   ├── MusicLangVisitor.py
│   │   └── ...
│   │
│   ├── compiler/
│   │   ├── ast_nodes.py
│   │   ├── ast_builder.py
│   │   ├── ast_printer.py
│   │   ├── parser.py
│   │   ├── semantic.py
│   │   └── interpreter.py
│   │
│   ├── audio/
│   │   ├── audio_engine.py
│   │   └── midi_exporter.py
│   │
│   ├── gui/
│   │   └── music_visualizer.py
│   │
│   └── main.py
│
├── tests/
│
├── examples/
│
├── output/
│
├── vscode-musiclang/
│
└── README.md
```

### Descrição dos diretórios

**grammar/**

Contém a gramática formal da linguagem, definida no arquivo `MusicLang.g4`.

**src/generated/**

Armazena os arquivos Python gerados automaticamente pelo ANTLR. Eles implementam o analisador léxico, o parser e o visitor.

**src/compiler/**

Contém a implementação das etapas do compilador:

- `ast_nodes.py`: definição dos nós da AST.
- `ast_builder.py`: construção da AST a partir da árvore de análise gerada pelo parser.
- `ast_printer.py`: representação textual da AST.
- `parser.py`: análise léxica e sintática.
- `semantic.py`: análise semântica e validação do programa.
- `interpreter.py`: execução da AST e geração dos eventos musicais.

**src/audio/**

Contém os módulos responsáveis pela exportação e reprodução de áudio.

**src/gui/**

Implementa a interface gráfica e a visualização da AST.

**examples/**

Armazena exemplos de programas escritos em MusicLang.

**tests/**

Contém os casos de teste da linguagem.

**assets/soundfonts/**

Armazena os bancos de instrumentos utilizados na síntese de áudio.

**output/**

Diretório destinado aos arquivos MIDI e WAV gerados.

---


# 4. Instalação

A MusicLang foi desenvolvida em Python e utiliza ferramentas multiplataforma. Sua instalação pode ser realizada tanto no Windows quanto em distribuições Linux.

As instruções abaixo apresentam os procedimentos para Windows e Ubuntu/Debian.

## 4.1. Pré-requisitos

Antes de instalar o projeto, verifique se possui:

| Tecnologia | Versão utilizada no desenvolvimento |
|---|---|
| Python | 3.12.7 |
| Java | 24.0.1 |
| ANTLR | 4.13.2 |

Também são utilizadas as bibliotecas Python:

- antlr4-python3-runtime
- pretty_midi
- pygame

Para reprodução e síntese de áudio, o projeto utiliza FluidSynth e arquivos SoundFont.

## 4.2. Instalação no Windows

### Pré-requisitos

Instale:

1. Python 3.12 ou superior compatível.
2. Java (JDK ou JRE).
3. Visual Studio Code (opcional).

Verifique as instalações:

```powershell
python --version
java -version
```

### Criar ambiente virtual

Na raiz do projeto:

```powershell
python -m venv .venv
```

Ative o ambiente:

```powershell
.\.venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a ativação:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Execute novamente:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar dependências

```powershell
python -m pip install --upgrade pip

pip install antlr4-python3-runtime==4.13.2
pip install pretty_midi
pip install pygame==2.6.1
```

### Configurar o ANTLR

O arquivo ANTLR deve estar disponível em:

```text
tools/antlr-4.13.2-complete.jar
```

Gere os arquivos Python:

```powershell
java -jar .\tools\antlr-4.13.2-complete.jar `
    -Dlanguage=Python3 `
    -visitor `
    -no-listener `
    -Xexact-output-dir `
    -o .\src\generated `
    .\grammar\MusicLang.g4
```

### Configurar o FluidSynth

O projeto utiliza o FluidSynth para síntese de áudio.

O executável utilizado no ambiente Windows está em:

```text
tools/fluidsynth/fluidsynth-v2.6.3-win10-x64-cpp11/bin/fluidsynth.exe
```

O SoundFont utilizado é:

```text
assets/soundfonts/GeneralUser-GS.sf2
```

---

## 4.3. Instalação no Linux

As instruções desta seção utilizam Ubuntu e Debian como referência. Em outras distribuições, os nomes dos pacotes e comandos de instalação podem variar.

### Instalar pré-requisitos

Abra o terminal e execute:

```bash
sudo apt update

sudo apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    python3-tk \
    openjdk-21-jre \
    fluidsynth \
    fluid-soundfont-gm
```

Esses pacotes instalam:

- Python 3.
- Gerenciador de pacotes pip.
- Suporte a ambientes virtuais.
- Tkinter para a interface gráfica.
- Java para execução do ANTLR.
- FluidSynth para síntese de áudio.
- SoundFont General MIDI.

Verifique as instalações:

```bash
python3 --version
java -version
fluidsynth --version
```

### Obter o projeto

Clone o repositório ou copie a pasta do projeto para o computador.

Entre na pasta:

```bash
cd MusicGrammar
```

### Criar ambiente virtual

```bash
python3 -m venv .venv
```

Ative o ambiente:

```bash
source .venv/bin/activate
```

Com o ambiente ativado, o terminal deverá indicar o ambiente virtual no início da linha de comando.

### Instalar dependências Python

```bash
python -m pip install --upgrade pip

pip install antlr4-python3-runtime==4.13.2
pip install pretty_midi
pip install pygame==2.6.1
```

### Configurar o ANTLR

O arquivo `antlr-4.13.2-complete.jar` pode continuar na pasta `tools/`.

Gere os arquivos Python:

```bash
java -jar ./tools/antlr-4.13.2-complete.jar \
    -Dlanguage=Python3 \
    -visitor \
    -no-listener \
    -Xexact-output-dir \
    -o ./src/generated \
    ./grammar/MusicLang.g4
```

### Configurar o FluidSynth

No Linux, o FluidSynth pode ser instalado diretamente pelo gerenciador de pacotes.

Verifique se está disponível:

```bash
which fluidsynth
```

O comando deverá retornar o caminho do executável, geralmente:

```text
/usr/bin/fluidsynth
```

O SoundFont instalado pelo pacote `fluid-soundfont-gm` pode ser localizado com:

```bash
find /usr/share/sounds -name "*.sf2"
```

O projeto também pode utilizar o arquivo `GeneralUser-GS.sf2`, caso ele esteja disponível em:

```text
assets/soundfonts/GeneralUser-GS.sf2
```

**Observação:** caso o projeto esteja configurado para procurar exclusivamente o executável FluidSynth dentro da pasta `tools/`, será necessário adaptar essa configuração para localizar o executável instalado no sistema.

---

## 4.4. Gerar novamente os arquivos da gramática

Esse procedimento é válido tanto para Windows quanto para Linux.

Sempre que o arquivo `grammar/MusicLang.g4` for modificado, é necessário gerar novamente os arquivos do ANTLR.

Windows:

```powershell
java -jar .\tools\antlr-4.13.2-complete.jar `
    -Dlanguage=Python3 `
    -visitor `
    -no-listener `
    -Xexact-output-dir `
    -o .\src\generated `
    .\grammar\MusicLang.g4
```

Linux:

```bash
java -jar ./tools/antlr-4.13.2-complete.jar \
    -Dlanguage=Python3 \
    -visitor \
    -no-listener \
    -Xexact-output-dir \
    -o ./src/generated \
    ./grammar/MusicLang.g4
```

---

# 5. Como funciona o compilador

O processamento de um programa MusicLang é dividido em etapas.

```text
       Arquivo .music
              |
              v
       Análise Léxica
              |
              v
      Análise Sintática
              |
              v
        Construção AST
              |
              v
      Análise Semântica
              |
              v
         Interpretador
              |
              v
       Eventos Musicais
              |
       +------+------+
       |             |
       v             v
    Arquivo MIDI   Arquivo WAV
```

## 5.1. Análise léxica

A análise léxica identifica os elementos individuais do código, chamados de tokens.

Exemplos de tokens:

- Palavras reservadas: `tempo`, `instr`, `vol`, `if`, `else`, `while`.
- Tipos: `int`, `float`, `string`.
- Notas: `C4`, `D4`, `F#5`.
- Identificadores: `contador`, `velocidade`.
- Variáveis musicais: `$melodia`.
- Operadores: `+`, `-`, `*`, `/`, `==`, `>`.
- Literais: números e strings.

Caracteres não reconhecidos são reportados como erros léxicos, com indicação da linha e coluna.

## 5.2. Análise sintática

A análise sintática verifica se a sequência de tokens respeita as regras da gramática.

Por exemplo:

```music
tempo 120
instr piano
```

É uma estrutura válida.

Já:

```music
int idade =
```

É uma declaração incompleta e produz um erro sintático.

## 5.3. Construção da AST

Depois da análise sintática, o visitor percorre a árvore de análise e constrói uma Árvore Sintática Abstrata.

A AST representa a estrutura lógica do programa, removendo detalhes desnecessários da sintaxe.

Exemplo:

```music
tempo 120
instr piano

$melodia = (C4:1 D4:1 E4:2)
$melodia
```

A AST contém nós que representam:

- Configuração do andamento.
- Seleção de instrumento.
- Atribuição de variável musical.
- Sequência de notas.
- Reprodução da variável musical.

A implementação utiliza classes específicas para cada tipo de nó, como `TempoNode`, `InstrumentNode`, `MusicAssignmentNode`, `SequenceNode` e `NoteNode`.

## 5.4. Análise semântica

A análise semântica verifica se o programa faz sentido de acordo com as regras da linguagem.

São verificadas situações como:

- Uso de variáveis não declaradas.
- Atribuição de tipos incompatíveis.
- Referência a músicas inexistentes.
- Instrumentos não reconhecidos.
- Andamento fora do intervalo permitido.
- Volume fora do intervalo permitido.
- Divisão por zero.
- Oitavas inválidas.
- Durações inválidas.
- Quantidade negativa de repetições.

A análise utiliza uma tabela de símbolos para armazenar informações sobre as variáveis e seus respectivos tipos e escopos.

## 5.5. Interpretação

Após a validação, o interpretador percorre a AST e executa as instruções.

No caso das instruções musicais, são gerados eventos contendo informações como:

- Nota.
- Acidente musical.
- Oitava.
- Duração.
- Frequência.
- Tempo inicial.
- Instrumento.
- Volume.
- BPM.
- Linha de origem no código.

Esses eventos são utilizados pelo sistema de áudio para gerar a composição.

---

# 6. Estrutura da linguagem

A MusicLang possui dois grupos principais de instruções:

**Instruções gerais de programação:**

- Declaração de variáveis.
- Atribuição.
- Expressões matemáticas.
- Condicionais.
- Laços de repetição.

**Instruções musicais:**

- Configuração do andamento.
- Seleção de instrumento.
- Controle de volume.
- Declaração de sequências musicais.
- Reprodução de notas e sequências.
- Repetição de elementos musicais.

## 6.1. Palavras reservadas

| Palavra | Função |
|---|---|
| `int` | Declara uma variável inteira |
| `float` | Declara uma variável decimal |
| `string` | Declara uma variável textual |
| `if` | Inicia uma condição |
| `else` | Define uma alternativa |
| `while` | Inicia um laço de repetição |
| `tempo` | Define o andamento musical |
| `instr` | Seleciona o instrumento |
| `vol` | Define o volume |
| `use soundfont` | Declara uma configuração de SoundFont |
| `default` | Representa o SoundFont padrão |
| `parallel` | Declara uma estrutura de pistas paralelas na gramática |

## 6.2. Identificadores

Identificadores representam nomes de variáveis.

Exemplos válidos:

```music
idade
contador
velocidade
minha_musica
```

A regra geral é:

- Começar com uma letra ou `_`.
- Conter letras, números ou `_`.
- Não começar com números.

Variáveis musicais utilizam o prefixo `$`:

```music
$melodia
$refrão
$introducao
```

Para evitar problemas com caracteres especiais, recomenda-se utilizar letras sem acentuação nos identificadores.

## 6.3. Comentários

Comentários começam com `//`.

Tudo que aparece depois desse símbolo na mesma linha é ignorado pelo compilador.

```music
// Esta é uma configuração musical

tempo 120
instr piano // Seleciona o piano
vol 80
```

---

# 7. Gramática da MusicLang

A gramática é definida utilizando ANTLR 4 no arquivo:

```text
grammar/MusicLang.g4
```

A seguir está a gramática correspondente à versão implementada antes da inclusão do suporte completo a pausas.

```antlr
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

ifStatement
    : 'if' '(' condition ')' block ('else' block)?
    ;

whileStatement
    : 'while' '(' condition ')' block
    ;

block
    : '{' statement* '}'
    ;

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
    | MUSIC_ID
    | '(' musicExpression+ ')'
    ;

parallelStatement
    : 'parallel' '{' musicExpression+ '}'
    ;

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

NOTE
    : [A-G] [#b]? [0-9]? (':' [0-9]+ ('.' [0-9]+)?)?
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
```

## 7.1. Regras principais da gramática

| Regra | Responsabilidade |
|---|---|
| `program` | Define o programa completo |
| `statement` | Define as instruções permitidas |
| `variableDeclaration` | Declara variáveis |
| `assignment` | Atualiza variáveis |
| `ifStatement` | Define condicionais |
| `whileStatement` | Define laços |
| `tempoStatement` | Configura o BPM |
| `instrumentStatement` | Seleciona instrumentos |
| `volumeStatement` | Configura o volume |
| `musicAssignment` | Armazena sequências musicais |
| `musicSequence` | Agrupa notas e elementos musicais |
| `musicPlayback` | Executa elementos musicais |
| `musicExpression` | Representa elementos e repetições |
| `condition` | Define condições |
| `expression` | Define expressões matemáticas |
| `NOTE` | Reconhece notas musicais |
| `MUSIC_ID` | Reconhece variáveis musicais |

---

# 8. Regras e convenções musicais

## 8.1. Notas musicais

A linguagem utiliza a notação internacional:

| Nota | Nome em português |
|---|---|
| C | Dó |
| D | Ré |
| E | Mi |
| F | Fá |
| G | Sol |
| A | Lá |
| B | Si |

Uma nota pode conter:

- Nome.
- Acidente musical opcional.
- Oitava opcional.
- Duração opcional.

Exemplos:

```music
C
D4
E5
F#4
Bb3
G#5
```

## 8.2. Acidentes musicais

A linguagem reconhece:

- `#`: sustenido.
- `b`: bemol.

Exemplos:

```music
C#4
Db4
F#5
Bb3
```

O acidente altera a frequência da nota em um semitom.

## 8.3. Oitavas

A oitava é indicada por um número após o nome da nota.

Exemplos:

```music
C3
C4
C5
C6
```

O intervalo permitido pelo analisador semântico é de 0 a 8.

Caso a oitava não seja informada, a linguagem utiliza a oitava padrão definida pelo construtor da AST.

## 8.4. Duração das notas

A duração é definida após dois-pontos (`:`).

Exemplos:

```music
C4:1
D4:2
E4:0.5
F4:1.5
```

A duração é expressa em tempos musicais, não em segundos.

| Duração | Representação | Figura musical |
|---|---:|---|
| 4 tempos | `4` | Semibreve |
| 2 tempos | `2` | Mínima |
| 1 tempo | `1` | Semínima |
| 0.5 tempo | `0.5` | Colcheia |
| 0.25 tempo | `0.25` | Semicolcheia |

Também são permitidas outras durações positivas, como `0.75` e `1.5`.

**Atenção:** a duração é interpretada como uma quantidade de tempos. A figura musical correspondente depende do contexto do compasso e do andamento.

## 8.5. Andamento musical (BPM)

O BPM representa a quantidade de batidas por minuto.

Para configurar o andamento:

```music
tempo 120
```

O analisador semântico aceita valores entre 20 e 300 BPM.

A duração de uma nota em segundos é calculada por:

\[
T = D \times \frac{60}{BPM}
\]

Onde:

- \(T\): duração em segundos.
- \(D\): duração da nota em tempos.
- \(BPM\): andamento da música.

Exemplo:

```music
tempo 120
C4:2
```

Uma nota de dois tempos em 120 BPM dura:

\[
T = 2 \times \frac{60}{120} = 1 \text{ segundo}
\]

## 8.6. Sequências musicais

Uma sequência é delimitada por parênteses.

```music
$melodia = (C4:1 D4:1 E4:1 F4:2)
```

Os elementos são interpretados na ordem em que aparecem.

---

# 9. Variáveis e expressões

A MusicLang possui três tipos primitivos.

## 9.1. Inteiro — int

Armazena números inteiros.

```music
int idade = 21
int contador = 0
int repeticoes = 4
```

## 9.2. Decimal — float

Armazena números decimais.

```music
float velocidade = 1.5
float frequencia = 440.0
float volume_inicial = 80.5
```

## 9.3. Texto — string

Armazena sequências de caracteres.

```music
string titulo = "Minha musica"
string compositor = "Autor"
```

## 9.4. Atribuição

Uma variável já declarada pode receber um novo valor:

```music
int contador = 10

contador = 20
```

Não é permitido atribuir um valor incompatível com o tipo declarado.

Exemplo inválido:

```music
int idade = "vinte"
```

## 9.5. Operadores aritméticos

| Operador | Operação |
|---|---|
| `+` | Adição |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `()` | Agrupamento |
| `+` unário | Sinal positivo |
| `-` unário | Sinal negativo |

Exemplo:

```music
int resultado = (10 + 5) * 2
float media = resultado / 2
```

A divisão por zero é identificada pela análise semântica.

## 9.6. Variáveis musicais

As variáveis musicais armazenam sequências de notas.

Elas utilizam `$` no início do identificador.

```music
$introducao = (C4:1 D4:1 E4:2)
$refrão = (G4:1 E4:1 C4:2)
```

Para reproduzir:

```music
$introducao
$refrão
```

Uma sequência pode utilizar uma variável musical previamente declarada:

```music
$parte1 = (C4:1 D4:1 E4:1)
$parte2 = (F4:1 G4:1 A4:2)

$parte1
$parte2
```

---

# 10. Estruturas de controle

Além dos recursos musicais, a linguagem possui estruturas tradicionais de programação.

## 10.1. Condicional if

Permite executar instruções dependendo de uma condição.

```music
int idade = 21

if (idade >= 18) {
    vol 80
}
```

## 10.2. Condicional if/else

Permite definir dois caminhos de execução.

```music
int volume_atual = 80

if (volume_atual > 50) {
    vol 80
} else {
    vol 30
}
```

## 10.3. Operadores relacionais

| Operador | Significado |
|---|---|
| `==` | Igual |
| `!=` | Diferente |
| `>` | Maior |
| `<` | Menor |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

## 10.4. Laço while

Executa um bloco enquanto uma condição for verdadeira.

```music
int contador = 0

while (contador < 3) {
    vol 70
    contador = contador + 1
}
```

O interpretador possui um limite de segurança de 10.000 iterações por execução de laço, evitando execuções infinitas.

---

# 11. Recursos musicais

## 11.1. Configuração do instrumento

A instrução `instr` seleciona o instrumento utilizado na reprodução.

O projeto disponibiliza os seguintes identificadores:

| Instrumento | Identificador GM |
|---|---:|
| piano | 0 |
| electric_piano | 4 |
| guitar | 24 |
| violin | 40 |
| viola | 41 |
| cello | 42 |
| trumpet | 56 |
| flute | 73 |

Exemplos:

```music
instr piano
```

Ou utilizando o número do programa General MIDI:

```music
instr 40
```

Os números de instrumento seguem a numeração General MIDI de 0 a 127.

## 11.2. Controle de volume

A instrução `vol` controla o volume da reprodução.

```music
vol 80
```

O intervalo aceito é de 0 a 100.

## 11.3. Configuração de SoundFont

A gramática permite declarar uma configuração de SoundFont:

```music
use soundfont "assets/soundfonts/GeneralUser-GS.sf2"
```

Também existe a forma:

```music
use soundfont default
```

A configuração de SoundFont ainda não está completamente integrada ao interpretador. O uso efetivo do banco de timbres é realizado pela infraestrutura de áudio configurada no projeto.

## 11.4. Repetição de elementos musicais

A gramática permite utilizar `*` para repetir um elemento musical.

Exemplo:

```music
$melodia = (C4:1 D4:1 E4:1)

$melodia * 3
```

Isso representa três repetições da sequência.

Também é possível repetir uma nota:

```music
C4:1 * 4
```

A quantidade de repetições deve ser não negativa.

## 11.5. Pistas paralelas

A gramática possui uma estrutura destinada à representação de elementos musicais paralelos:

```music
parallel {
    C4:1 D4:1 E4:1
}
```

Entretanto, a execução de pistas paralelas ainda não está implementada no interpretador atual. Portanto, essa construção não deve ser considerada um recurso operacional da versão atual.

---

# 12. Exemplo completo

O exemplo abaixo demonstra a utilização dos principais recursos da linguagem:

```music
// Configuracoes musicais
tempo 120
instr piano
vol 80

// Variaveis tradicionais
int repeticoes = 2
float velocidade = 1.5
string titulo = "Minha primeira musica"

// Declaracao de sequencias
$introducao = (
    C4:1
    D4:1
    E4:1
    F4:2
)

$refrão = (
    G4:1
    E4:1
    C4:2
)

// Estrutura condicional
if (repeticoes > 0) {
    vol 90
} else {
    vol 40
}

// Estrutura de repeticao
int contador = 0

while (contador < 2) {
    $introducao
    contador = contador + 1
}

// Reproducao da sequencia principal
$refrão
```

O programa configura o ambiente musical, declara variáveis, cria sequências, executa estruturas de controle e reproduz as melodias.

---

# 13. Executando arquivos .music

Os programas da MusicLang utilizam a extensão `.music`.

Os arquivos podem ser criados em qualquer editor de texto, incluindo o Visual Studio Code.

## 13.1. Criando um arquivo

Crie um arquivo chamado:

```text
examples/primeira_musica.music
```

Escreva o seguinte código:

```music
tempo 120
instr piano
vol 80

$melodia = (
    C4:1
    D4:1
    E4:1
    F4:2
)

$melodia
```

Salve o arquivo.

## 13.2. Executar no Windows

Ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Execute:

```powershell
python .\src\main.py .\examples\primeira_musica.music
```

## 13.3. Executar no Linux

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Execute:

```bash
python ./src/main.py ./examples/primeira_musica.music
```

## 13.4. Opções de execução

As opções disponíveis são as mesmas nos dois sistemas operacionais.

| Opção | Descrição |
|---|---|
| `--play` | Reproduz a música |
| `--gui` | Abre a interface gráfica |
| `--midi` | Exporta a composição para MIDI |
| `--wav` | Exporta a composição para WAV |
| `--soundfont` | Indica o arquivo SoundFont utilizado |

### Reprodução

Windows:

```powershell
python .\src\main.py .\examples\primeira_musica.music --play
```

Linux:

```bash
python ./src/main.py ./examples/primeira_musica.music --play
```

### Interface gráfica

Windows:

```powershell
python .\src\main.py .\examples\primeira_musica.music --gui
```

Linux:

```bash
python ./src/main.py ./examples/primeira_musica.music --gui
```

No Linux, é necessário possuir um ambiente gráfico e o pacote `python3-tk` instalado.

### Exportar MIDI

Windows:

```powershell
python .\src\main.py .\examples\primeira_musica.music --midi
```

Linux:

```bash
python ./src/main.py ./examples/primeira_musica.music --midi
```

### Exportar WAV

Windows:

```powershell
python .\src\main.py .\examples\primeira_musica.music --wav
```

Linux:

```bash
python ./src/main.py ./examples/primeira_musica.music --wav
```

### Exportar com caminho personalizado

Linux:

```bash
python ./src/main.py ./examples/primeira_musica.music \
    --midi ./output/minha_musica.mid \
    --wav ./output/minha_musica.wav
```

Windows:

```powershell
python .\src\main.py .\examples\primeira_musica.music `
    --midi .\output\minha_musica.mid `
    --wav .\output\minha_musica.wav
```

---

## 13.5. Executar os testes

Com o ambiente virtual ativado:

Windows:

```powershell
python -m pytest
```

Linux:

```bash
python -m pytest
```

Caso o pytest não esteja instalado:

```bash
pip install pytest
```

---

## 13.6. Encerrar o ambiente virtual

Para sair do ambiente virtual em qualquer sistema:

```bash
deactivate
```

---

## 13.7. Observações sobre compatibilidade

A MusicLang utiliza Python e ANTLR, permitindo que a maior parte do compilador funcione em diferentes sistemas operacionais.

Entretanto, alguns componentes podem depender de configurações específicas:

- O caminho do executável FluidSynth deve ser configurado de acordo com o sistema operacional.
- Os caminhos dos arquivos devem utilizar recursos multiplataforma, preferencialmente `pathlib`.
- A abertura automática de arquivos de áudio deve considerar o sistema operacional.
- No Linux, a interface Tkinter necessita de um ambiente gráfico.
- A reprodução de áudio pode depender da configuração do servidor de som do sistema.

O objetivo é manter uma única implementação da linguagem, com a mesma gramática, AST, análise semântica e interpretador em Windows e Linux.

---

# 14. Exportação de áudio

A MusicLang permite exportar as composições para diferentes formatos.

## 14.1. Reprodução

Para executar uma música e iniciar sua reprodução:

```powershell
python .\src\main.py .\examples\primeira_musica.music --play
```

## 14.2. Exportar MIDI

Para gerar um arquivo MIDI:

```powershell
python .\src\main.py .\examples\primeira_musica.music --midi
```

Também é possível escolher o caminho de saída:

```powershell
python .\src\main.py .\examples\primeira_musica.music --midi .\output\minha_musica.mid
```

O MIDI armazena informações musicais, como notas, durações e instrumentos, podendo ser aberto em programas de edição musical.

## 14.3. Exportar WAV

Para gerar um arquivo WAV:

```powershell
python .\src\main.py .\examples\primeira_musica.music --wav
```

Com caminho personalizado:

```powershell
python .\src\main.py .\examples\primeira_musica.music --wav .\output\minha_musica.wav
```

## 14.4. Exportar MIDI e WAV simultaneamente

```powershell
python .\src\main.py .\examples\primeira_musica.music --midi .\output\musica.mid --wav .\output\musica.wav
```

## 14.5. Utilizar a interface gráfica

Para abrir a interface gráfica:

```powershell
python .\src\main.py .\examples\primeira_musica.music --gui
```

## 14.6. Utilizar o SoundFont

O projeto também disponibiliza a opção de indicar um SoundFont:

```powershell
python .\src\main.py .\examples\primeira_musica.music --soundfont .\assets\soundfonts\GeneralUser-GS.sf2
```

A disponibilidade de cada opção depende da configuração do ambiente e dos recursos implementados na versão utilizada.

---

# 15. Interface gráfica

A MusicLang possui uma interface gráfica desenvolvida com Tkinter.

A interface permite visualizar a estrutura do programa e acompanhar a reprodução musical.

Entre os recursos disponíveis estão:

- Visualização da AST.
- Navegação pela árvore.
- Zoom e rolagem.
- Painel de propriedades dos nós.
- Exibição do código-fonte.
- Destaque da linha relacionada à reprodução.
- Controles de reprodução, pausa, retomada e parada.
- Barra de progresso.

A árvore exibida representa a **Árvore Sintática Abstrata (AST)**, e não a árvore completa de análise sintática gerada pelo ANTLR.

Isso permite visualizar a estrutura lógica do programa de maneira mais simples.

---

# 16. Extensão para Visual Studio Code

O projeto possui uma extensão experimental para o Visual Studio Code, localizada em:

```text
vscode-musiclang/
```

A extensão adiciona suporte à edição de arquivos `.music`.

Recursos previstos e implementados na extensão:

- Reconhecimento da extensão `.music`.
- Realce de sintaxe (*Syntax Highlighting*).
- Coloração de notas musicais.
- Identificação de palavras reservadas.
- Destaque de variáveis musicais.
- Realce de comentários e strings.
- Fechamento automático de parênteses e chaves.
- Sugestões de palavras-chave.
- Sugestões de instrumentos.
- Sugestões de notas musicais.
- Snippets de estruturas da linguagem.
- Sugestões de variáveis identificadas no código.

O autocomplete é baseado em regras e expressões regulares, não sendo uma análise semântica completa do programa.

A extensão pode ser empacotada em um arquivo `.vsix` e instalada pelo menu de extensões do Visual Studio Code, utilizando a opção **Install from VSIX**.

---

# 17. Regras semânticas e validações

A análise semântica é responsável por verificar se as instruções respeitam as regras da linguagem.

As principais validações são:

| Regra | Comportamento |
|---|---|
| Variável não declarada | Impede utilização de identificadores inexistentes |
| Tipo incompatível | Impede atribuição incompatível com o tipo declarado |
| Variável fora do escopo | Impede acesso a variáveis fora do escopo permitido |
| Música não declarada | Impede reprodução de variáveis musicais inexistentes |
| Instrumento inválido | Aceita somente instrumentos reconhecidos ou números GM válidos |
| BPM inválido | Exige valores entre 20 e 300 |
| Volume inválido | Exige valores entre 0 e 100 |
| Divisão por zero | Identifica divisões inválidas |
| Oitava inválida | Aceita oitavas de 0 a 8 |
| Duração inválida | Exige duração maior que zero |
| Repetição negativa | Impede quantidade negativa de repetições |

## 17.1. Exemplos de códigos inválidos

### Variável não declarada

```music
idade = 20
```

Erro: a variável `idade` não foi declarada.

### Tipo incompatível

```music
int idade = "vinte"
```

Erro: não é possível atribuir uma string a uma variável inteira.

### Instrumento inválido

```music
instr instrumento_inexistente
```

Erro: instrumento não reconhecido.

### BPM inválido

```music
tempo 500
```

Erro: o BPM deve estar entre 20 e 300.

### Volume inválido

```music
vol 120
```

Erro: o volume deve estar entre 0 e 100.

### Divisão por zero

```music
int resultado = 10 / 0
```

Erro: divisão por zero.

### Oitava inválida

```music
C9:1
```

Erro: a oitava deve estar entre 0 e 8.

### Duração inválida

```music
C4:0
```

Erro: a duração deve ser maior que zero.

---

# 18. Testes

O projeto possui testes destinados a verificar o funcionamento das diferentes etapas do compilador.

Os testes estão organizados em categorias.

## 18.1. Testes léxicos

Verificam se o lexer identifica corretamente os tokens e rejeita caracteres inválidos.

Exemplos:

- Caracteres não reconhecidos.
- Símbolos inválidos.
- Identificadores musicais incompletos.
- Símbolos inválidos no código.

## 18.2. Testes sintáticos

Verificam se os programas respeitam a gramática.

Exemplos:

- Declarações incompletas.
- Parênteses ausentes.
- Chaves ausentes.
- Operadores ausentes.

## 18.3. Testes semânticos

Verificam as regras de tipos, variáveis e elementos musicais.

Exemplos:

- Variáveis não declaradas.
- Tipos incompatíveis.
- Músicas não declaradas.
- Instrumentos inválidos.
- BPM inválido.
- Volume inválido.
- Divisão por zero.
- Variáveis fora do escopo.
- Comparações incompatíveis.
- Repetições negativas.
- Oitavas inválidas.
- Durações iguais a zero.

## 18.4. Executar os testes

Com o ambiente virtual ativado:

```powershell
python -m pytest
```

Caso seja necessário executar um arquivo específico:

```powershell
python -m pytest .\tests\
```

A suíte de testes deve ser executada após modificações na gramática, AST, análise semântica ou interpretador.

---

# 19. Limitações atuais

A MusicLang está em desenvolvimento. Alguns recursos já estão implementados e outros fazem parte da evolução planejada da linguagem.

| Recurso | Situação |
|---|---|
| Análise léxica | Implementada |
| Análise sintática | Implementada |
| Construção da AST | Implementada |
| Análise semântica | Implementada |
| Tipos int, float e string | Implementados |
| Declaração e atribuição | Implementadas |
| Condicional if/else | Implementado |
| Laço while | Implementado |
| Variáveis musicais | Implementadas |
| Sequências musicais | Implementadas |
| Repetição de elementos musicais | Implementada |
| Configuração de BPM | Implementada |
| Seleção de instrumentos | Implementada |
| Controle de volume | Implementado |
| Geração de eventos musicais | Implementada |
| Exportação MIDI | Implementada |
| Exportação WAV | Implementada |
| Interface gráfica | Implementada |
| Syntax Highlighting | Implementado na extensão |
| Autocomplete | Implementado na extensão |
| Execução de pistas paralelas | Pendente |
| Integração completa de SoundFont no interpretador | Pendente |
| Suporte completo a pausas musicais | Em desenvolvimento |

---

# 20. Autoria

Projeto acadêmico desenvolvido como uma implementação de Linguagem de Domínio Específico (DSL) para a disciplina de **Compiladores**.

**Nome do projeto:** MusicLang  
**Linguagem de implementação:** Python  
**Gerador de analisador:** ANTLR 4  
**Domínio:** Música e composição musical

---

**MusicLang — Transformando música em código.** 🎼