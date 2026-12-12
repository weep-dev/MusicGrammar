
import time
import re
import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import fields, is_dataclass
from pathlib import Path

import pygame

from compiler.ast_nodes import ASTNode


class MusicVisualizer:

    # ---------------------------------------------------------
    # CONFIGURAÇÕES VISUAIS
    # ---------------------------------------------------------

    BG = "#171a21"
    PANEL = "#202631"
    PANEL_LIGHT = "#272f3b"
    EDITOR_BG = "#191e27"
    BORDER = "#343e4d"

    TEXT = "#e6edf5"
    TEXT_MUTED = "#929eaf"

    ACCENT = "#62a0ea"
    GREEN = "#53c68c"
    RED = "#e06c75"
    YELLOW = "#e5c07b"
    PURPLE = "#c678dd"
    CYAN = "#56b6c2"

    NODE_WIDTH = 170
    NODE_HEIGHT = 58
    HORIZONTAL_GAP = 35
    LEVEL_GAP = 105
    MARGIN = 60

    COLORS = {
        "ProgramNode": "#29496b",
        "BlockNode": "#29496b",
        "VariableDeclarationNode": "#315d50",
        "AssignmentNode": "#315d50",
        "IfNode": "#70552e",
        "WhileNode": "#70552e",
        "NoteNode": "#694c83",
        "SequenceNode": "#694c83",
        "RepeatNode": "#694c83",
        "MusicVariableNode": "#694c83",
        "MusicAssignmentNode": "#694c83",
        "MusicPlaybackNode": "#694c83",
        "TempoNode": "#375c70",
        "InstrumentNode": "#375c70",
        "VolumeNode": "#375c70",
        "SoundfontNode": "#375c70",
        "ParallelNode": "#375c70",
    }

    def __init__(self, ast, events, wav_path, source_code, source_nodes):
        self.ast = ast
        self.events = events
        self.wav_path = Path(wav_path)
        self.source_code = source_code
        self.source_nodes = source_nodes or {}

        self.root = tk.Tk()
        self.root.title("MusicLang Studio")
        self.root.geometry("1450x900")
        self.root.minsize(1050, 700)
        self.root.configure(bg=self.BG)

        self.tree_items = {}
        self.node_rectangles = {}

        self.selected_node_id = None
        self.active_node_id = None
        self.current_event_index = -1

        self.playing = False
        self.paused = False
        self.started_at = None
        self.elapsed_before_pause = 0.0

        self.total_duration = max(
            (
                event.start_time + event.duration_seconds
                for event in self.events
            ),
            default=0.0
        )

        self.status = tk.StringVar(value="Pronto")
        self.progress_text = tk.StringVar(value="00:00 / 00:00")
        self.note_text = tk.StringVar(value="Nenhuma nota em execução")
        self.node_type_text = tk.StringVar(value="Nenhum nó selecionado")

        self.node_positions = {}
        self.subtree_widths = {}
        self.zoom = 1.0

        self._initialize_audio()
        self._configure_styles()
        self._build_interface()
        self._draw_ast()

        self.root.protocol("WM_DELETE_WINDOW", self._close)

    # ---------------------------------------------------------
    # ÁUDIO
    # ---------------------------------------------------------

    def _initialize_audio(self):
        try:
            pygame.mixer.init()
        except pygame.error as error:
            raise RuntimeError(
                f"Não foi possível inicializar o áudio: {error}"
            ) from error

        if not self.wav_path.is_file():
            raise RuntimeError(
                f"Arquivo WAV não encontrado: {self.wav_path}"
            )

    # ---------------------------------------------------------
    # ESTILOS
    # ---------------------------------------------------------

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Dark.Horizontal.TProgressbar",
            background=self.GREEN,
            troughcolor=self.PANEL_LIGHT,
            borderwidth=0,
            lightcolor=self.GREEN,
            darkcolor=self.GREEN
        )

        style.configure(
            "Dark.Vertical.TScrollbar",
            background=self.PANEL_LIGHT,
            troughcolor=self.PANEL,
            borderwidth=0,
            arrowcolor=self.TEXT_MUTED
        )

        style.configure(
            "Dark.Horizontal.TScrollbar",
            background=self.PANEL_LIGHT,
            troughcolor=self.PANEL,
            borderwidth=0,
            arrowcolor=self.TEXT_MUTED
        )

    # ---------------------------------------------------------
    # INTERFACE
    # ---------------------------------------------------------

    def _build_interface(self):

        # Cabeçalho superior.
        header = tk.Frame(self.root, bg=self.PANEL, height=66)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        brand = tk.Frame(header, bg=self.PANEL)
        brand.pack(side=tk.LEFT, padx=22, pady=10)

        tk.Label(
            brand,
            text="♫",
            font=("Segoe UI Symbol", 25, "bold"),
            bg=self.PANEL,
            fg=self.ACCENT
        ).pack(side=tk.LEFT, padx=(0, 10))

        title_frame = tk.Frame(brand, bg=self.PANEL)
        title_frame.pack(side=tk.LEFT)

        tk.Label(
            title_frame,
            text="MusicLang",
            font=("Segoe UI", 15, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="MUSIC DEVELOPMENT STUDIO",
            font=("Segoe UI", 7, "bold"),
            bg=self.PANEL,
            fg=self.TEXT_MUTED
        ).pack(anchor="w")

        header_right = tk.Frame(header, bg=self.PANEL)
        header_right.pack(side=tk.RIGHT, padx=22)

        tk.Label(
            header_right,
            text="●",
            font=("Segoe UI", 10),
            bg=self.PANEL,
            fg=self.GREEN
        ).pack(side=tk.LEFT, padx=(0, 7))

        tk.Label(
            header_right,
            text="AST compilada",
            font=("Segoe UI", 9),
            bg=self.PANEL,
            fg=self.TEXT_MUTED
        ).pack(side=tk.LEFT)

        # Linha divisória.
        tk.Frame(
            self.root,
            bg=self.BORDER,
            height=1
        ).pack(fill=tk.X)

        # Área principal redimensionável.
        main = tk.PanedWindow(
            self.root,
            orient=tk.HORIZONTAL,
            bg=self.BG,
            sashwidth=5,
            sashrelief=tk.FLAT,
            bd=0
        )
        main.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        # Painel esquerdo: AST.
        left = tk.Frame(main, bg=self.PANEL)
        main.add(left, minsize=430, width=760)

        self._build_ast_panel(left)

        # Painel direito: propriedades e código.
        right = tk.Frame(main, bg=self.PANEL)
        main.add(right, minsize=350, width=500)

        self._build_inspector_panel(right)

        # Rodapé com controles.
        self._build_playback_panel()

    def _section_header(self, parent, title, subtitle=None):
        frame = tk.Frame(parent, bg=self.PANEL)
        frame.pack(fill=tk.X, padx=16, pady=(15, 10))

        tk.Label(
            frame,
            text=title,
            font=("Segoe UI", 11, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        ).pack(anchor="w")

        if subtitle:
            tk.Label(
                frame,
                text=subtitle,
                font=("Segoe UI", 8),
                bg=self.PANEL,
                fg=self.TEXT_MUTED
            ).pack(anchor="w", pady=(3, 0))

        return frame

    def _build_ast_panel(self, parent):

        self._section_header(
            parent,
            "Árvore Sintática Abstrata",
            "Estrutura hierárquica do programa"
        )

        # Toolbar da árvore.
        toolbar = tk.Frame(parent, bg=self.PANEL)
        toolbar.pack(fill=tk.X, padx=14, pady=(0, 10))

        self._button(
            toolbar, "＋", lambda: self._zoom(1.2),
            variant="secondary"
        )

        self._button(
            toolbar, "－", lambda: self._zoom(0.8),
            variant="secondary"
        )

        self._button(
            toolbar, "Ajustar", self._reset_zoom,
            variant="secondary"
        )

        self.zoom_label = tk.Label(
            toolbar,
            text="100%",
            font=("Consolas", 9),
            bg=self.PANEL,
            fg=self.TEXT_MUTED
        )
        self.zoom_label.pack(side=tk.RIGHT, padx=8)

        # Canvas.
        canvas_frame = tk.Frame(
            parent,
            bg=self.EDITOR_BG,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        canvas_frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=12,
            pady=(0, 12)
        )

        self.canvas = tk.Canvas(
            canvas_frame,
            bg=self.EDITOR_BG,
            highlightthickness=0,
            xscrollincrement=30,
            yscrollincrement=30
        )

        vertical = ttk.Scrollbar(
            canvas_frame,
            orient=tk.VERTICAL,
            command=self.canvas.yview,
            style="Dark.Vertical.TScrollbar"
        )

        horizontal = ttk.Scrollbar(
            canvas_frame,
            orient=tk.HORIZONTAL,
            command=self.canvas.xview,
            style="Dark.Horizontal.TScrollbar"
        )

        self.canvas.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        self.canvas.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

        canvas_frame.grid_rowconfigure(0, weight=1)
        canvas_frame.grid_columnconfigure(0, weight=1)

        self.canvas.bind("<Button-1>", self._clear_selection)
        self.canvas.bind("<MouseWheel>", self._mouse_wheel)
        self.canvas.bind("<Control-MouseWheel>", self._mouse_zoom)
        self.canvas.bind("<Shift-MouseWheel>", self._horizontal_scroll)

        # Legenda.
        legend = tk.Frame(parent, bg=self.PANEL)
        legend.pack(fill=tk.X, padx=15, pady=(0, 12))

        self._legend_item(legend, "#315d50", "Variáveis")
        self._legend_item(legend, "#70552e", "Controle")
        self._legend_item(legend, "#694c83", "Música")
        self._legend_item(legend, "#375c70", "Configuração")

    def _legend_item(self, parent, color, label):
        item = tk.Frame(parent, bg=self.PANEL)
        item.pack(side=tk.LEFT, padx=(0, 12))

        tk.Label(
            item,
            text="●",
            fg=color,
            bg=self.PANEL,
            font=("Segoe UI", 10)
        ).pack(side=tk.LEFT, padx=(0, 4))

        tk.Label(
            item,
            text=label,
            fg=self.TEXT_MUTED,
            bg=self.PANEL,
            font=("Segoe UI", 8)
        ).pack(side=tk.LEFT)

    def _build_inspector_panel(self, parent):

        self._section_header(
            parent,
            "Inspetor",
            "Detalhes do elemento selecionado"
        )

        # Cartão de informações.
        details_card = tk.Frame(
            parent,
            bg=self.EDITOR_BG,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        details_card.pack(fill=tk.X, padx=12, pady=(0, 15))

        details_header = tk.Frame(details_card, bg=self.EDITOR_BG)
        details_header.pack(fill=tk.X, padx=12, pady=(10, 5))

        tk.Label(
            details_header,
            text="PROPRIEDADES",
            font=("Segoe UI", 8, "bold"),
            bg=self.EDITOR_BG,
            fg=self.ACCENT
        ).pack(side=tk.LEFT)

        self.details = tk.Text(
            details_card,
            height=8,
            bg=self.EDITOR_BG,
            fg=self.TEXT,
            relief=tk.FLAT,
            font=("Consolas", 9),
            padx=12,
            pady=8,
            wrap=tk.WORD,
            insertbackground=self.TEXT,
            selectbackground="#355a80"
        )
        self.details.pack(fill=tk.X)
        self.details.insert(
            "1.0",
            "Selecione um nó da árvore para visualizar suas propriedades."
        )
        self.details.configure(state=tk.DISABLED)

        # Separador.
        tk.Frame(
            parent,
            bg=self.BORDER,
            height=1
        ).pack(fill=tk.X, padx=12, pady=(0, 12))

        self._section_header(
            parent,
            "Código-fonte",
            "Arquivo MusicLang"
        )

        # Editor com numeração de linhas.
        editor = tk.Frame(
            parent,
            bg=self.EDITOR_BG,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        editor.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))

        self.line_numbers = tk.Text(
            editor,
            width=4,
            padx=8,
            pady=10,
            bg="#202631",
            fg="#68778b",
            relief=tk.FLAT,
            font=("Consolas", 10),
            wrap=tk.NONE,
            state=tk.DISABLED,
            takefocus=0
        )
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        self.code = tk.Text(
            editor,
            bg=self.EDITOR_BG,
            fg="#d5dbe5",
            relief=tk.FLAT,
            font=("Consolas", 10),
            padx=12,
            pady=10,
            wrap=tk.NONE,
            insertbackground=self.TEXT,
            selectbackground="#355a80",
            undo=False
        )
        self.code.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        code_scroll = ttk.Scrollbar(
            editor,
            orient=tk.VERTICAL,
            command=self._editor_scroll,
            style="Dark.Vertical.TScrollbar"
        )
        code_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.code.configure(yscrollcommand=code_scroll.set)

        self.code.insert("1.0", self.source_code)
        self.code.configure(state=tk.DISABLED)

        self._update_line_numbers()
        self._configure_syntax_highlighting()
        self._apply_syntax_highlighting()

        self.code.tag_configure(
            "current_line",
            background="#294b3b",
            foreground="#ffffff"
        )

    def _editor_scroll(self, *args):
        self.code.yview(*args)
        self.line_numbers.yview(*args)

    def _update_line_numbers(self):
        count = max(1, len(self.source_code.splitlines()))

        self.line_numbers.configure(state=tk.NORMAL)
        self.line_numbers.delete("1.0", tk.END)

        self.line_numbers.insert(
            "1.0",
            "\n".join(str(i) for i in range(1, count + 1))
        )

        self.line_numbers.configure(state=tk.DISABLED)

    # ---------------------------------------------------------
    # REALCE DE SINTAXE
    # ---------------------------------------------------------

    def _configure_syntax_highlighting(self):

        self.code.tag_configure(
            "keyword",
            foreground="#c678dd"
        )

        self.code.tag_configure(
            "type",
            foreground="#56b6c2"
        )

        self.code.tag_configure(
            "number",
            foreground="#d19a66"
        )

        self.code.tag_configure(
            "string",
            foreground="#98c379"
        )

        self.code.tag_configure(
            "note",
            foreground="#e5c07b",
            font=("Consolas", 10, "bold")
        )

        self.code.tag_configure(
            "music_variable",
            foreground="#61afef"
        )

        self.code.tag_configure(
            "comment",
            foreground="#68778b"
        )

        self.code.tag_configure(
            "builtin",
            foreground="#56b6c2"
        )

    def _apply_syntax_highlighting(self):

        self.code.configure(state=tk.NORMAL)

        for tag in (
            "keyword", "type", "number", "string",
            "note", "music_variable", "comment", "builtin"
        ):
            self.code.tag_remove(tag, "1.0", tk.END)

        patterns = {
            "comment": r"//[^\n]*",
            "string": r'"(?:\\.|[^"\\])*"',
            "music_variable": r"\$[a-zA-Z_][a-zA-Z0-9_]*",
            "type": r"\b(?:int|float|string)\b",
            "keyword": r"\b(?:if|else|while|parallel)\b",
            "builtin": r"\b(?:tempo|instr|vol|use|soundfont|default)\b",
            "note": r"\b[A-G][#b]?[0-8]?(?::[0-9]+(?:\.[0-9]+)?)?\b",
            "number": r"\b\d+(?:\.\d+)?\b",
        }

        for tag, pattern in patterns.items():
            for match in re.finditer(pattern, self.source_code):
                start = f"1.0 + {match.start()} chars"
                end = f"1.0 + {match.end()} chars"
                self.code.tag_add(tag, start, end)

        if "current_line" in self.code.tag_names():
            self.code.tag_raise("current_line")

        self.code.configure(state=tk.DISABLED)

    # ---------------------------------------------------------
    # CONTROLES DE REPRODUÇÃO
    # ---------------------------------------------------------

    def _build_playback_panel(self):

        container = tk.Frame(self.root, bg=self.PANEL)
        container.pack(fill=tk.X, side=tk.BOTTOM)

        tk.Frame(
            container,
            bg=self.BORDER,
            height=1
        ).pack(fill=tk.X)

        content = tk.Frame(container, bg=self.PANEL)
        content.pack(fill=tk.X, padx=18, pady=12)

        # Linha de botões.
        buttons = tk.Frame(content, bg=self.PANEL)
        buttons.pack(fill=tk.X)

        self.play_button = self._button(
            buttons,
            "▶  Reproduzir",
            self.play,
            variant="primary"
        )

        self.pause_button = self._button(
            buttons,
            "Ⅱ  Pausar",
            self.pause,
            variant="secondary"
        )

        self.resume_button = self._button(
            buttons,
            "▶  Continuar",
            self.resume,
            variant="secondary"
        )

        self.stop_button = self._button(
            buttons,
            "■  Parar",
            self.stop,
            variant="danger"
        )

        self.pause_button.configure(state=tk.DISABLED)
        self.resume_button.configure(state=tk.DISABLED)
        self.stop_button.configure(state=tk.DISABLED)

        self.duration_label = tk.Label(
            buttons,
            text=f"Duração: {self._format_time(self.total_duration)}",
            bg=self.PANEL,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9)
        )
        self.duration_label.pack(side=tk.RIGHT, padx=8)

        # Barra de progresso.
        progress_area = tk.Frame(content, bg=self.PANEL)
        progress_area.pack(fill=tk.X, pady=(13, 0))

        self.progress = ttk.Progressbar(
            progress_area,
            mode="determinate",
            maximum=100,
            style="Dark.Horizontal.TProgressbar"
        )
        self.progress.pack(fill=tk.X, pady=(0, 8))

        info = tk.Frame(progress_area, bg=self.PANEL)
        info.pack(fill=tk.X)

        # Status.
        status_frame = tk.Frame(info, bg=self.PANEL)
        status_frame.pack(side=tk.LEFT)

        self.status_indicator = tk.Label(
            status_frame,
            text="●",
            bg=self.PANEL,
            fg=self.GREEN,
            font=("Segoe UI", 9)
        )
        self.status_indicator.pack(side=tk.LEFT, padx=(0, 5))

        tk.Label(
            status_frame,
            textvariable=self.status,
            bg=self.PANEL,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9)
        ).pack(side=tk.LEFT)

        # Nota atual.
        tk.Label(
            info,
            textvariable=self.note_text,
            bg=self.PANEL,
            fg=self.GREEN,
            font=("Segoe UI", 9, "bold")
        ).pack(side=tk.LEFT, padx=25)

        # Tempo.
        tk.Label(
            info,
            textvariable=self.progress_text,
            bg=self.PANEL,
            fg=self.TEXT_MUTED,
            font=("Consolas", 9)
        ).pack(side=tk.RIGHT)

        self.progress_text.set(
            f"00:00 / {self._format_time(self.total_duration)}"
        )

    def _button(self, parent, text, command, variant="secondary"):

        styles = {
            "primary": {
                "bg": "#286b4d",
                "active": "#34865f",
                "fg": "#ffffff"
            },
            "secondary": {
                "bg": "#354152",
                "active": "#465a73",
                "fg": "#e6edf5"
            },
            "danger": {
                "bg": "#60383e",
                "active": "#82454d",
                "fg": "#ffffff"
            }
        }

        colors = styles[variant]

        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=colors["bg"],
            fg=colors["fg"],
            activebackground=colors["active"],
            activeforeground="#ffffff",
            relief=tk.FLAT,
            padx=15,
            pady=8,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            bd=0
        )

        button.pack(side=tk.LEFT, padx=(0, 7))
        return button

    # ---------------------------------------------------------
    # CONSTRUÇÃO DA ÁRVORE
    # ---------------------------------------------------------

    def _get_children(self, node):
        children = []

        if not is_dataclass(node):
            return children

        for field in fields(node):
            if field.name == "line":
                continue

            value = getattr(node, field.name)

            if isinstance(value, ASTNode):
                children.append(value)

            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, ASTNode):
                        children.append(item)

        return children

    def _node_label(self, node):
        name = type(node).__name__

        if name == "NoteNode":
            octave = node.octave if node.octave is not None else 4
            return (
                f"Nota\n{node.note}{node.accidental}{octave}"
                f"  |  {node.duration}"
            )

        if name == "MusicVariableNode":
            return f"Variável musical\n{node.name}"

        if name == "VariableDeclarationNode":
            return f"Declaração\n{node.var_type} {node.name}"

        if name == "MusicAssignmentNode":
            return f"Atribuição musical\n{node.name}"

        if name == "InstrumentNode":
            return f"Instrumento\n{node.instrument}"

        if name == "TempoNode":
            return "Configuração\nBPM"

        if name == "VolumeNode":
            return "Configuração\nVolume"

        if name == "SequenceNode":
            return f"Sequência musical\n{len(node.elements)} elementos"

        if name == "MusicPlaybackNode":
            return "Execução musical"

        if name == "RepeatNode":
            return "Repetição musical"

        if name == "ProgramNode":
            return "Programa"

        if name == "IfNode":
            return "Condicional\nIF / ELSE"

        if name == "WhileNode":
            return "Laço de repetição\nWHILE"

        return name.replace("Node", "")

    def _measure_node(self, node):
        node_id = id(node)
        children = self._get_children(node)

        if not children:
            width = self.NODE_WIDTH
        else:
            children_width = sum(
                self._measure_node(child)
                for child in children
            )

            children_width += self.HORIZONTAL_GAP * (len(children) - 1)

            width = max(self.NODE_WIDTH, children_width)

        self.subtree_widths[node_id] = width
        return width

    def _draw_ast(self):
        self.canvas.delete("all")

        self.tree_items.clear()
        self.node_rectangles.clear()
        self.node_positions.clear()
        self.subtree_widths.clear()

        total_width = self._measure_node(self.ast)
        canvas_width = max(900, total_width + self.MARGIN * 2)

        self._position_node(
            self.ast,
            self.MARGIN,
            0
        )

        max_depth = max(
            (depth for _, _, depth in self.node_positions.values()),
            default=0
        )

        canvas_height = (
            (max_depth + 1) * self.LEVEL_GAP
            + self.MARGIN * 2
        )

        self.canvas.configure(
            scrollregion=(
                0,
                0,
                canvas_width,
                canvas_height
            )
        )

        self._draw_connections(self.ast)
        self._draw_nodes(self.ast)
        self._update_node_colors()

    def _position_node(self, node, left, depth):
        node_id = id(node)
        width = self.subtree_widths[node_id]

        center_x = left + width / 2
        center_y = self.MARGIN + depth * self.LEVEL_GAP

        self.node_positions[node_id] = (
            center_x,
            center_y,
            depth
        )

        children = self._get_children(node)

        if not children:
            return

        total_children_width = sum(
            self.subtree_widths[id(child)]
            for child in children
        )

        total_children_width += (
            self.HORIZONTAL_GAP * (len(children) - 1)
        )

        child_left = center_x - total_children_width / 2

        for child in children:
            child_width = self.subtree_widths[id(child)]

            self._position_node(
                child,
                child_left,
                depth + 1
            )

            child_left += child_width + self.HORIZONTAL_GAP

    def _draw_connections(self, node):
        parent_id = id(node)
        parent_x, parent_y, _ = self.node_positions[parent_id]

        children = self._get_children(node)

        for child in children:
            child_x, child_y, _ = self.node_positions[id(child)]

            start_y = parent_y + self.NODE_HEIGHT / 2
            end_y = child_y - self.NODE_HEIGHT / 2
            middle_y = (start_y + end_y) / 2

            self.canvas.create_line(
                parent_x,
                start_y,
                parent_x,
                middle_y,
                child_x,
                middle_y,
                child_x,
                end_y,
                fill="#526174",
                width=2,
                smooth=True
            )

            self._draw_connections(child)

    def _draw_nodes(self, node):
        node_id = id(node)
        center_x, center_y, _ = self.node_positions[node_id]

        x1 = center_x - self.NODE_WIDTH / 2
        y1 = center_y - self.NODE_HEIGHT / 2
        x2 = center_x + self.NODE_WIDTH / 2
        y2 = center_y + self.NODE_HEIGHT / 2

        tag = f"node_{node_id}"

        rectangle = self.canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill=self.COLORS.get(
                type(node).__name__,
                "#424e60"
            ),
            outline="#71849c",
            width=1.5,
            tags=("node", tag)
        )

        self.canvas.create_text(
            center_x,
            center_y,
            text=self._node_label(node),
            fill="#ffffff",
            font=("Segoe UI", 9, "bold"),
            width=self.NODE_WIDTH - 14,
            justify=tk.CENTER,
            tags=("node", tag)
        )

        self.tree_items[node_id] = tag
        self.node_rectangles[node_id] = rectangle

        self.canvas.tag_bind(
            tag,
            "<Button-1>",
            lambda event, current=node: self._select_node(current)
        )

        for child in self._get_children(node):
            self._draw_nodes(child)

    # ---------------------------------------------------------
    # SELEÇÃO E INFORMAÇÕES
    # ---------------------------------------------------------

    def _select_node(self, node):
        self.selected_node_id = id(node)

        self._show_node_details(node)
        self._update_node_colors()

        self._highlight_line(getattr(node, "line", 0))

    def _clear_selection(self, event):
        current = self.canvas.find_withtag("current")

        if current:
            tags = self.canvas.gettags(current[0])

            if "node" in tags:
                return

        self.selected_node_id = None
        self._update_node_colors()

    def _show_node_details(self, node):
        details = [
            f"Tipo: {type(node).__name__}",
            f"Identificador: {id(node)}",
            f"Linha: {getattr(node, 'line', 0)}"
        ]

        if is_dataclass(node):
            for field in fields(node):
                if field.name == "line":
                    continue

                value = getattr(node, field.name)

                if isinstance(value, ASTNode):
                    value = type(value).__name__

                elif isinstance(value, list):
                    value = f"{len(value)} elementos"

                details.append(f"{field.name}: {value}")

        self.details.configure(state=tk.NORMAL)
        self.details.delete("1.0", tk.END)
        self.details.insert("1.0", "\n".join(details))
        self.details.configure(state=tk.DISABLED)

        self.node_type_text.set(type(node).__name__)

    def _update_node_colors(self):
        for node_id, rectangle in self.node_rectangles.items():
            node = self.source_nodes.get(node_id)

            if node is None and node_id == id(self.ast):
                node = self.ast

            if node is None:
                node = self._find_in_ast(self.ast, node_id)

            if node is None:
                continue

            color = self.COLORS.get(
                type(node).__name__,
                "#424e60"
            )

            if node_id == self.active_node_id:
                color = "#218653"

            elif node_id == self.selected_node_id:
                color = "#356a9d"

            self.canvas.itemconfigure(
                rectangle,
                fill=color
            )

    def _find_in_ast(self, node, target_id):
        if id(node) == target_id:
            return node

        for child in self._get_children(node):
            result = self._find_in_ast(child, target_id)

            if result is not None:
                return result

        return None

    def _highlight_line(self, line):
        self.code.configure(state=tk.NORMAL)
        self.code.tag_remove("current_line", "1.0", tk.END)

        if line > 0:
            start = f"{line}.0"
            end = f"{line}.end"

            self.code.tag_add("current_line", start, end)
            self.code.see(start)
            self.line_numbers.see(start)

        self.code.configure(state=tk.DISABLED)

    def _highlight_event(self, event_index):
        if event_index < 0 or event_index >= len(self.events):
            return

        event = self.events[event_index]

        source_id = getattr(event, "source_node_id", None)

        if source_id is None:
            return

        node = self.source_nodes.get(source_id)

        if node is None:
            return

        self.active_node_id = source_id

        self._update_node_colors()
        self._show_node_details(node)
        self._highlight_line(event.line)

        self.note_text.set(
            f"♫  Nota atual: {event.note}{event.accidental}{event.octave}"
        )

        self.current_event_index = event_index
        self._center_on_node(source_id)

    def _center_on_node(self, node_id):
        tag = self.tree_items.get(node_id)

        if not tag:
            return

        bbox = self.canvas.bbox(tag)

        if not bbox:
            return

        x1, y1, x2, y2 = bbox
        region = self.canvas.cget("scrollregion")

        if not region:
            return

        values = [
            float(value)
            for value in self.canvas.tk.splitlist(region)
        ]

        width = values[2] - values[0]
        height = values[3] - values[1]

        if width > 0:
            target_x = max(
                0,
                min(1, (x1 + x2) / 2 / width - 0.5)
            )
            self.canvas.xview_moveto(target_x)

        if height > 0:
            target_y = max(
                0,
                min(1, (y1 + y2) / 2 / height - 0.5)
            )
            self.canvas.yview_moveto(target_y)

    # ---------------------------------------------------------
    # ZOOM E NAVEGAÇÃO
    # ---------------------------------------------------------

    def _zoom(self, factor):
        new_zoom = self.zoom * factor

        if new_zoom < 0.4 or new_zoom > 2.5:
            return

        self.zoom = new_zoom

        self.canvas.scale(
            "all",
            0,
            0,
            factor,
            factor
        )

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

        self.zoom_label.configure(
            text=f"{int(self.zoom * 100)}%"
        )

    def _reset_zoom(self):
        self.zoom = 1.0
        self._draw_ast()

        self.zoom_label.configure(text="100%")

    def _mouse_wheel(self, event):
        self.canvas.yview_scroll(
            -1 if event.delta > 0 else 1,
            "units"
        )

    def _mouse_zoom(self, event):
        self._zoom(
            1.1 if event.delta > 0 else 0.9
        )

    def _horizontal_scroll(self, event):
        self.canvas.xview_scroll(
            -1 if event.delta > 0 else 1,
            "units"
        )

    # ---------------------------------------------------------
    # REPRODUÇÃO
    # ---------------------------------------------------------

    def _format_time(self, seconds):
        seconds = max(0, int(seconds))
        minutes = seconds // 60
        remaining = seconds % 60

        return f"{minutes:02d}:{remaining:02d}"

    def _current_elapsed(self):
        if self.paused:
            return self.elapsed_before_pause

        if not self.playing or self.started_at is None:
            return self.elapsed_before_pause

        return (
            self.elapsed_before_pause
            + time.monotonic()
            - self.started_at
        )

    def play(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(str(self.wav_path))
            pygame.mixer.music.play()

        except pygame.error as error:
            messagebox.showerror("Erro de áudio", str(error))
            return

        self.elapsed_before_pause = 0.0
        self.started_at = time.monotonic()

        self.playing = True
        self.paused = False
        self.current_event_index = -1
        self.active_node_id = None

        self.status.set("Reproduzindo")
        self.status_indicator.configure(fg=self.GREEN)
        self.note_text.set("Preparando primeira nota")

        self.play_button.configure(state=tk.DISABLED)
        self.pause_button.configure(state=tk.NORMAL)
        self.resume_button.configure(state=tk.DISABLED)
        self.stop_button.configure(state=tk.NORMAL)

        self.progress["value"] = 0

        self._update_node_colors()
        self._tick()

    def pause(self):
        if not self.playing or self.paused:
            return

        self.elapsed_before_pause = self._current_elapsed()
        pygame.mixer.music.pause()

        self.paused = True
        self.status.set("Pausado")
        self.status_indicator.configure(fg=self.YELLOW)

        self.pause_button.configure(state=tk.DISABLED)
        self.resume_button.configure(state=tk.NORMAL)

    def resume(self):
        if not self.playing or not self.paused:
            return

        pygame.mixer.music.unpause()

        self.started_at = time.monotonic()
        self.paused = False

        self.status.set("Reproduzindo")
        self.status_indicator.configure(fg=self.GREEN)

        self.pause_button.configure(state=tk.NORMAL)
        self.resume_button.configure(state=tk.DISABLED)

        self._tick()

    def stop(self):
        pygame.mixer.music.stop()

        self.playing = False
        self.paused = False
        self.started_at = None
        self.elapsed_before_pause = 0.0
        self.current_event_index = -1
        self.active_node_id = None

        self.progress["value"] = 0

        self.progress_text.set(
            f"00:00 / {self._format_time(self.total_duration)}"
        )

        self.status.set("Reprodução interrompida")
        self.status_indicator.configure(fg=self.RED)
        self.note_text.set("Nenhuma nota em execução")

        self.play_button.configure(state=tk.NORMAL)
        self.pause_button.configure(state=tk.DISABLED)
        self.resume_button.configure(state=tk.DISABLED)
        self.stop_button.configure(state=tk.DISABLED)

        self._update_node_colors()
        self._highlight_line(0)

    def _tick(self):
        if not self.playing or self.paused:
            return

        elapsed = self._current_elapsed()

        percentage = 0

        if self.total_duration > 0:
            percentage = min(
                100,
                (elapsed / self.total_duration) * 100
            )

        self.progress["value"] = percentage

        self.progress_text.set(
            f"{self._format_time(elapsed)} / "
            f"{self._format_time(self.total_duration)}"
        )

        for index, event in enumerate(self.events):
            start = event.start_time
            end = start + event.duration_seconds

            if start <= elapsed < end:
                if index != self.current_event_index:
                    self._highlight_event(index)
                break

        if (
            elapsed >= self.total_duration
            or not pygame.mixer.music.get_busy()
        ):
            self._finish()
            return

        self.root.after(20, self._tick)

    def _finish(self):
        pygame.mixer.music.stop()

        self.playing = False
        self.paused = False
        self.started_at = None
        self.elapsed_before_pause = 0.0

        self.progress["value"] = 100

        self.progress_text.set(
            f"{self._format_time(self.total_duration)} / "
            f"{self._format_time(self.total_duration)}"
        )

        self.status.set("Reprodução concluída")
        self.status_indicator.configure(fg=self.GREEN)
        self.note_text.set("Música finalizada")

        self.play_button.configure(state=tk.NORMAL)
        self.pause_button.configure(state=tk.DISABLED)
        self.resume_button.configure(state=tk.DISABLED)
        self.stop_button.configure(state=tk.DISABLED)

    # ---------------------------------------------------------
    # ENCERRAMENTO
    # ---------------------------------------------------------

    def _close(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        finally:
            self.root.destroy()

    def run(self):
        self.root.mainloop()
