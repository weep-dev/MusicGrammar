
import os
import shutil
import subprocess
import sys
from pathlib import Path

from audio.midi_exporter import MidiExporter


PROJECT_ROOT = Path(__file__).resolve().parents[2]

WINDOWS_FLUIDSYNTH = (
    PROJECT_ROOT
    / "tools"
    / "fluidsynth"
    / "fluidsynth-v2.6.3-win10-x64-cpp11"
    / "bin"
    / "fluidsynth.exe"
)

DEFAULT_SOUNDFONT = (
    PROJECT_ROOT
    / "assets"
    / "soundfonts"
    / "GeneralUser-GS.sf2"
)


class AudioEngineError(Exception):
    pass


def find_fluidsynth():
    if sys.platform == "win32":
        if not WINDOWS_FLUIDSYNTH.is_file():
            raise AudioEngineError(
                f"FluidSynth não encontrado: {WINDOWS_FLUIDSYNTH}"
            )
        return str(WINDOWS_FLUIDSYNTH)

    executable = shutil.which("fluidsynth")

    if executable is None:
        raise AudioEngineError(
            "FluidSynth não encontrado. Instale com: "
            "sudo apt install fluidsynth"
        )

    return executable


class AudioEngine:
    def __init__(
        self,
        fluidsynth_path=None,
        soundfont_path=DEFAULT_SOUNDFONT
    ):
        self.fluidsynth_path = (
            str(fluidsynth_path)
            if fluidsynth_path is not None
            else find_fluidsynth()
        )

        self.soundfont_path = Path(soundfont_path)
        self.midi_exporter = MidiExporter()

    def export_midi(self, events, output_path):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        return self.midi_exporter.export(events, output_path)

    def render_wav(self, midi_path, output_path):
        midi_path = Path(midi_path)
        output_path = Path(output_path)

        if not Path(self.fluidsynth_path).is_file():
            raise AudioEngineError(
                f"FluidSynth não encontrado: {self.fluidsynth_path}"
            )

        if not self.soundfont_path.is_file():
            raise AudioEngineError(
                f"SoundFont não encontrado: {self.soundfont_path}"
            )

        if not midi_path.is_file():
            raise AudioEngineError(
                f"Arquivo MIDI não encontrado: {midi_path}"
            )

        output_path.parent.mkdir(parents=True, exist_ok=True)

        command = [
            str(self.fluidsynth_path),
            "-ni",
            "-F", str(output_path),
            "-r", "44100",
            str(self.soundfont_path),
            str(midi_path)
        ]

        try:
            subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )

        except subprocess.CalledProcessError as error:
            raise AudioEngineError(
                "Falha ao renderizar o áudio:\n"
                + (error.stderr or error.stdout or str(error))
            ) from error

        if not output_path.is_file() or output_path.stat().st_size == 0:
            raise AudioEngineError(
                "FluidSynth não gerou um arquivo WAV válido."
            )

        return output_path

    def play(self, wav_path):
        wav_path = Path(wav_path)

        if not wav_path.is_file():
            raise AudioEngineError(
                f"Arquivo WAV não encontrado: {wav_path}"
            )

        try:
            if sys.platform == "win32":
                os.startfile(str(wav_path))
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(wav_path)])
            else:
                subprocess.Popen(["xdg-open", str(wav_path)])

        except OSError as error:
            raise AudioEngineError(
                f"Não foi possível abrir o áudio: {error}"
            ) from error

import os
import shutil
import subprocess
import sys
from pathlib import Path

from audio.midi_exporter import MidiExporter


PROJECT_ROOT = Path(__file__).resolve().parents[2]

WINDOWS_FLUIDSYNTH = (
    PROJECT_ROOT
    / "tools"
    / "fluidsynth"
    / "fluidsynth-v2.6.3-win10-x64-cpp11"
    / "bin"
    / "fluidsynth.exe"
)

DEFAULT_SOUNDFONT = (
    PROJECT_ROOT
    / "assets"
    / "soundfonts"
    / "GeneralUser-GS.sf2"
)


class AudioEngineError(Exception):
    pass


def find_fluidsynth():
    if sys.platform == "win32":
        if not WINDOWS_FLUIDSYNTH.is_file():
            raise AudioEngineError(
                f"FluidSynth não encontrado: {WINDOWS_FLUIDSYNTH}"
            )
        return str(WINDOWS_FLUIDSYNTH)

    executable = shutil.which("fluidsynth")

    if executable is None:
        raise AudioEngineError(
            "FluidSynth não encontrado. Instale com: "
            "sudo apt install fluidsynth"
        )

    return executable


class AudioEngine:
    def __init__(
        self,
        fluidsynth_path=None,
        soundfont_path=DEFAULT_SOUNDFONT
    ):
        self.fluidsynth_path = (
            str(fluidsynth_path)
            if fluidsynth_path is not None
            else find_fluidsynth()
        )

        self.soundfont_path = Path(soundfont_path)
        self.midi_exporter = MidiExporter()

    def export_midi(self, events, output_path):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        return self.midi_exporter.export(events, output_path)

    def render_wav(self, midi_path, output_path):
        midi_path = Path(midi_path)
        output_path = Path(output_path)

        if not Path(self.fluidsynth_path).is_file():
            raise AudioEngineError(
                f"FluidSynth não encontrado: {self.fluidsynth_path}"
            )

        if not self.soundfont_path.is_file():
            raise AudioEngineError(
                f"SoundFont não encontrado: {self.soundfont_path}"
            )

        if not midi_path.is_file():
            raise AudioEngineError(
                f"Arquivo MIDI não encontrado: {midi_path}"
            )

        output_path.parent.mkdir(parents=True, exist_ok=True)

        command = [
            str(self.fluidsynth_path),
            "-ni",
            "-F", str(output_path),
            "-r", "44100",
            str(self.soundfont_path),
            str(midi_path)
        ]

        try:
            subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )

        except subprocess.CalledProcessError as error:
            raise AudioEngineError(
                "Falha ao renderizar o áudio:\n"
                + (error.stderr or error.stdout or str(error))
            ) from error

        if not output_path.is_file() or output_path.stat().st_size == 0:
            raise AudioEngineError(
                "FluidSynth não gerou um arquivo WAV válido."
            )

        return output_path

    def play(self, wav_path):
        wav_path = Path(wav_path)

        if not wav_path.is_file():
            raise AudioEngineError(
                f"Arquivo WAV não encontrado: {wav_path}"
            )

        try:
            if sys.platform == "win32":
                os.startfile(str(wav_path))
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(wav_path)])
            else:
                subprocess.Popen(["xdg-open", str(wav_path)])

        except OSError as error:
            raise AudioEngineError(
                f"Não foi possível abrir o áudio: {error}"
            ) from error
