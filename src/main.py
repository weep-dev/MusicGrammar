
import argparse
from pathlib import Path

from audio.audio_engine import (
    AudioEngine,
    AudioEngineError,
    DEFAULT_SOUNDFONT
)

from compiler.parser import MusicLangAnalyzer
from compiler.semantic import MusicLangSemanticAnalyzer
from compiler.ast_printer import print_ast

from compiler.interpreter import (
    MusicLangInterpreter,
    MusicLangRuntimeError
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_output_path(value, default_path):
    if value is True:
        return default_path

    path = Path(value)

    if not path.is_absolute():
        path = Path.cwd() / path

    return path


def main():
    argument_parser = argparse.ArgumentParser(
        description="Compilador da linguagem MusicLang"
    )

    argument_parser.add_argument(
        "arquivo",
        help="Caminho do arquivo .music"
    )

    argument_parser.add_argument(
        "--play",
        action="store_true",
        help="Gera e reproduz o áudio no player padrão"
    )

    argument_parser.add_argument(
        "--gui",
        action="store_true",
        help="Abre o visualizador gráfico da AST com reprodução sincronizada"
    )

    argument_parser.add_argument(
        "--midi",
        nargs="?",
        const=True,
        default=False,
        metavar="CAMINHO",
        help="Exporta MIDI, opcionalmente informando o caminho"
    )

    argument_parser.add_argument(
        "--wav",
        nargs="?",
        const=True,
        default=False,
        metavar="CAMINHO",
        help="Exporta WAV, opcionalmente informando o caminho"
    )

    argument_parser.add_argument(
        "--soundfont",
        help="Caminho de um arquivo SoundFont .sf2"
    )

    args = argument_parser.parse_args()

    file_path = Path(args.arquivo)

    if not file_path.is_absolute():
        file_path = Path.cwd() / file_path

    if not file_path.is_file():
        print(f"Arquivo não encontrado: {file_path}")
        return

    source_code = file_path.read_text(encoding="utf-8-sig")

    analyzer = MusicLangAnalyzer()
    result = analyzer.analyze(source_code)

    print("\n========== MUSICLANG ==========")

    if not result["success"]:
        print("\nForam encontrados erros:")

        for error_type, error in result["errors"]:
            print(
                f"[{error_type}] "
                f"Linha {error['line']}, "
                f"coluna {error['column']}: "
                f"{error['message']}"
            )

        print("\n===============================")
        return

    print("\nAnálise léxica: OK")
    print("Análise sintática: OK")

    ast = result["ast"]

    semantic_analyzer = MusicLangSemanticAnalyzer()
    semantic_errors = semantic_analyzer.analyze(ast)

    if semantic_errors:
        print("\nForam encontrados erros semânticos:")

        for error in semantic_errors:
            print(
                f"[Semântico] Linha {error['line']}: "
                f"{error['message']}"
            )

        print("\n===============================")
        return

    print("Análise semântica: OK")

    print("\nAST:")
    print_ast(ast)

    print("\n===============================")

    try:
        interpreter = MusicLangInterpreter()
        events = interpreter.execute(ast)

        print("\n========== EVENTOS MUSICAIS ==========")

        for index, event in enumerate(events, start=1):
            print(
                f"{index:03d} | "
                f"Nota: {event.note}{event.accidental}{event.octave} | "
                f"Frequência: {event.frequency:.2f} Hz | "
                f"Início: {event.start_time:.2f}s | "
                f"Duração: {event.duration_seconds:.2f}s | "
                f"Instrumento: {event.instrument} "
                f"(GM {event.instrument_program}) | "
                f"Volume: {event.volume} | "
                f"BPM: {event.tempo} | "
                f"Linha: {event.line}"
            )

        print(f"\nTotal de eventos: {len(events)}")

        output_dir = PROJECT_ROOT / "output"
        output_dir.mkdir(exist_ok=True)

        default_midi = output_dir / f"{file_path.stem}.mid"
        default_wav = output_dir / f"{file_path.stem}.wav"

        midi_requested = args.midi is not False
        wav_requested = args.wav is not False

        if args.play or args.gui:
            midi_requested = True
            wav_requested = True

        midi_path = None
        wav_path = None

        if midi_requested or wav_requested:
            engine = AudioEngine(
                soundfont_path=args.soundfont or DEFAULT_SOUNDFONT
            )

            if midi_requested:
                midi_path = resolve_output_path(
                    args.midi if args.midi is not False else True,
                    default_midi
                )

                engine.export_midi(events, midi_path)

                print(f"\nMIDI exportado: {midi_path}")

            if wav_requested:
                if not midi_requested:
                    midi_path = default_midi
                    engine.export_midi(events, midi_path)

                wav_path = resolve_output_path(
                    args.wav if args.wav is not False else True,
                    default_wav
                )

                engine.render_wav(midi_path, wav_path)

                print(f"WAV exportado: {wav_path}")

        if args.gui:
            from gui.music_visualizer import MusicVisualizer

            visualizer = MusicVisualizer(
                ast=ast,
                events=events,
                wav_path=wav_path,
                source_code=source_code,
                source_nodes=interpreter.source_nodes
            )

            visualizer.run()

        elif args.play:
            engine.play(wav_path)
            print("Reprodução iniciada!")

    except (
        MusicLangRuntimeError,
        AudioEngineError,
        ValueError,
        RuntimeError
    ) as error:
        print(f"\n[Execução] {error}")


if __name__ == "__main__":
    main()
