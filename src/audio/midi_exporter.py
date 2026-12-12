
from collections import defaultdict
from pathlib import Path

import pretty_midi


class MidiExporter:
    """Converte os eventos do MusicLang para um arquivo MIDI."""

    NOTE_NAMES = {
        "C": 0,
        "D": 2,
        "E": 4,
        "F": 5,
        "G": 7,
        "A": 9,
        "B": 11,
    }

    def export(self, events, output_path):
        if not events:
            raise ValueError("Não existem eventos musicais para exportar.")

        midi = pretty_midi.PrettyMIDI(initial_tempo=120)

        # Agrupa os eventos por instrumento.
        instruments = {}

        for event in events:
            program = int(event.instrument_program)

            if not 0 <= program <= 127:
                raise ValueError(
                    f"Programa MIDI inválido: {program}"
                )

            key = (program, event.instrument)

            if key not in instruments:
                instruments[key] = pretty_midi.Instrument(
                    program=program,
                    name=str(event.instrument)
                )

            pitch = self._get_midi_pitch(event)

            velocity = round(event.volume * 127 / 100)
            velocity = max(1, min(127, velocity))

            duration = max(0.01, event.duration_seconds)

            note = pretty_midi.Note(
                velocity=velocity,
                pitch=pitch,
                start=event.start_time,
                end=event.start_time + duration
            )

            instruments[key].notes.append(note)

        for instrument in instruments.values():
            midi.instruments.append(instrument)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        midi.write(str(output_path))

        return output_path

    def _get_midi_pitch(self, event):
        """
        Converte nota e oitava para número MIDI.

        Exemplo:
        C4 = 60
        A4 = 69
        """

        semitone = self.NOTE_NAMES[event.note.upper()]

        if event.accidental == "#":
            semitone += 1
        elif event.accidental == "b":
            semitone -= 1

        pitch = (event.octave + 1) * 12 + semitone

        if not 0 <= pitch <= 127:
            raise ValueError(
                f"Nota fora do intervalo MIDI: {event.note}{event.octave}"
            )

        return pitch
