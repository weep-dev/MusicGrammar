
from pathlib import Path

from audio.midi_exporter import MidiExporter
from compiler.interpreter import MusicLangInterpreter
from compiler.parser import MusicLangAnalyzer
from compiler.semantic import MusicLangSemanticAnalyzer


PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXAMPLE_FILE = PROJECT_ROOT / "examples" / "primeira_musica.music"
OUTPUT_FILE = PROJECT_ROOT / "output" / "primeira_musica.mid"


def main():
    source = EXAMPLE_FILE.read_text(encoding="utf-8-sig")

    # Análise léxica, sintática e construção da AST.
    analyzer = MusicLangAnalyzer()
    result = analyzer.analyze(source)

    if not result["success"]:
        print("Erros durante a análise:")
        for error in result["errors"]:
            print(error)
        return

    # Recupera a AST própria, não o dicionário do analisador.
    ast = result["ast"]

    if ast is None:
        raise RuntimeError("Não foi possível construir a AST.")

    # Análise semântica.
    semantic_analyzer = MusicLangSemanticAnalyzer()
    semantic_analyzer.analyze(ast)

    # Interpretação.
    interpreter = MusicLangInterpreter()
    events = interpreter.execute(ast)

    # Exportação MIDI.
    exporter = MidiExporter()
    midi_path = exporter.export(events, OUTPUT_FILE)

    print("\nExportação MIDI concluída!")
    print(f"Eventos exportados: {len(events)}")
    print(f"Arquivo: {midi_path}")


if __name__ == "__main__":
    main()
