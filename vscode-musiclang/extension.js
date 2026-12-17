
const vscode = require("vscode");

const INSTRUMENTS = [
    "piano",
    "electric_piano",
    "guitar",
    "violin",
    "viola",
    "cello",
    "trumpet",
    "flute",
    "clarinet",
    "acoustic_bass"
];

const KEYWORDS = [
    {
        label: "tempo",
        detail: "Define o andamento da música",
        insertText: "tempo "
    },
    {
        label: "instr",
        detail: "Define o instrumento musical",
        insertText: "instr "
    },
    {
        label: "vol",
        detail: "Define o volume (0-100)",
        insertText: "vol "
    },
    {
        label: "if",
        detail: "Estrutura condicional",
        insertText: new vscode.SnippetString(
            "if (${1:condicao}) {\n\t$0\n}"
        )
    },
    {
        label: "else",
        detail: "Alternativa da estrutura condicional",
        insertText: new vscode.SnippetString(
            "else {\n\t$0\n}"
        )
    },
    {
        label: "while",
        detail: "Laço de repetição",
        insertText: new vscode.SnippetString(
            "while (${1:condicao}) {\n\t$0\n}"
        )
    },
    {
        label: "parallel",
        detail: "Estrutura de execução paralela",
        insertText: new vscode.SnippetString(
            "parallel {\n\t$0\n}"
        )
    },
    {
        label: "track",
        detail: "Declara uma pista musical independente",
        insertText: new vscode.SnippetString(
            "track ${1:nome} {\n\tinstr ${2:piano}\n\tvol ${3:80}\n\t${4:C4:1 D4:1 E4:1}\n}"
        )
    }
];

const TYPES = [
    {
        label: "int",
        detail: "Tipo inteiro",
        insertText: "int "
    },
    {
        label: "float",
        detail: "Tipo decimal",
        insertText: "float "
    },
    {
        label: "string",
        detail: "Tipo texto",
        insertText: "string "
    }
];

function createItem(label, detail, kind, insertText) {
    const item = new vscode.CompletionItem(label, kind);

    item.detail = detail;

    if (insertText !== undefined) {
        item.insertText = insertText;
    }

    return item;
}

function getDeclaredVariables(document) {
    const text = document.getText();
    const variables = [];

    const variableRegex =
        /\b(int|float|string)\s+([a-zA-Z_][a-zA-Z0-9_]*)/g;

    let match;

    while ((match = variableRegex.exec(text)) !== null) {
        variables.push({
            name: match[2],
            type: match[1]
        });
    }

    return variables;
}

function getMusicVariables(document) {
    const text = document.getText();
    const variables = new Set();

    const regex = /\$[a-zA-Z_][a-zA-Z0-9_]*(?=\s*=)/g;

    let match;

    while ((match = regex.exec(text)) !== null) {
        variables.add(match[0]);
    }

    return [...variables];
}

function getInstrumentSuggestions() {
    return INSTRUMENTS.map(name =>
        createItem(
            name,
            "Instrumento musical",
            vscode.CompletionItemKind.EnumMember,
            name
        )
    );
}

function getNoteSuggestions() {
    const notes = [];
    const names = ["C", "D", "E", "F", "G", "A", "B"];
    const accidentals = ["", "#", "b"];

    for (let octave = 0; octave <= 8; octave++) {
        for (const name of names) {
            for (const accidental of accidentals) {
                const note = `${name}${accidental}${octave}`;

                notes.push(
                    createItem(
                        note,
                        "Nota musical",
                        vscode.CompletionItemKind.Value,
                        note + ":1"
                    )
                );
            }
        }
    }

    return notes;
}

function getSnippetSuggestions() {
    return [
        createItem(
            "Sequência musical",
            "Cria uma sequência de notas",
            vscode.CompletionItemKind.Snippet,
            new vscode.SnippetString(
                "(${1:C4:1} ${2:D4:1} ${3:E4:1})"
            )
        ),
        createItem(
            "Declaração de variável",
            "Declara uma variável tipada",
            vscode.CompletionItemKind.Snippet,
            new vscode.SnippetString(
                "int ${1:nome} = ${2:0}"
            )
        ),
        createItem(
            "Atribuição musical",
            "Cria uma variável musical",
            vscode.CompletionItemKind.Snippet,
            new vscode.SnippetString(
                "\\$${1:melodia} = (${2:C4:1} ${3:D4:1})"
            )
        )
    ];
}

function activate(context) {
    const provider = vscode.languages.registerCompletionItemProvider(
        { language: "musiclang" },

        {
            provideCompletionItems(document, position) {
                const line = document.lineAt(position).text;
                const beforeCursor = line.substring(0, position.character);

                const items = [];

                // Instrumentos depois de "instr"
                if (/^\s*instr\s+\w*$/.test(beforeCursor)) {
                    return getInstrumentSuggestions();
                }

                // Palavras reservadas
                for (const keyword of KEYWORDS) {
                    items.push(
                        createItem(
                            keyword.label,
                            keyword.detail,
                            vscode.CompletionItemKind.Keyword,
                            keyword.insertText
                        )
                    );
                }

                // Tipos primitivos
                for (const type of TYPES) {
                    items.push(
                        createItem(
                            type.label,
                            type.detail,
                            vscode.CompletionItemKind.Class,
                            type.insertText
                        )
                    );
                }

                // Instrumentos
                items.push(...getInstrumentSuggestions());

                // Notas musicais
                items.push(...getNoteSuggestions());

                // Variáveis declaradas
                for (const variable of getDeclaredVariables(document)) {
                    items.push(
                        createItem(
                            variable.name,
                            `Variável ${variable.type}`,
                            vscode.CompletionItemKind.Variable,
                            variable.name
                        )
                    );
                }

                // Variáveis musicais
                for (const variable of getMusicVariables(document)) {
                    items.push(
                        createItem(
                            variable,
                            "Variável musical",
                            vscode.CompletionItemKind.Variable,
                            variable
                        )
                    );
                }

                // Estruturas prontas
                items.push(...getSnippetSuggestions());

                return items;
            }
        },

        "$",
        "#",
        ":"
    );

    context.subscriptions.push(provider);
}

function deactivate() {}

module.exports = {
    activate,
    deactivate
};
