import tkinter as tk

from configs.game_config import BOARD_SIZE
from core.rules import initial_board
from tournament.leaderboard import leaderboard_items, score


class MatchVisualizer:
    def __init__(self, cell_size=110, delay=0.5, fullscreen=False):
        self.cell_size = cell_size
        self.delay = delay
        self.board_size = BOARD_SIZE
        self.current_board = initial_board(self.board_size)
        width = self.cell_size * self.board_size + 360
        height = self.cell_size * self.board_size + 80

        self.root = tk.Tk()
        self.root.title("RL Board Game Tournament")
        self.root.geometry(f"{width}x{height}")
        self.root.minsize(760, 480)
        self.root.resizable(True, True)
        if fullscreen:
            self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", self._exit_fullscreen)
        self.root.grid_columnconfigure(0, minsize=320, weight=0)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        self.game_number_var = tk.StringVar(value="Game number: -")
        self.players_var = tk.StringVar(value="Players: -")
        self.status_var = tk.StringVar(value="")

        self.sidebar = tk.Frame(self.root, bg="#ffffff", width=320)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_columnconfigure(0, weight=1)
        self.sidebar.grid_rowconfigure(4, weight=1)

        title = tk.Label(
            self.sidebar,
            text="RL Board Game Tournament",
            font=("Segoe UI", 13, "bold"),
            anchor="w",
            padx=14,
            bg="#ffffff",
        )
        title.grid(row=0, column=0, sticky="ew", pady=(10, 3))

        match = tk.Label(
            self.sidebar,
            textvariable=self.game_number_var,
            font=("Segoe UI", 10, "bold"),
            anchor="w",
            padx=14,
            fg="#0f172a",
            bg="#ffffff",
        )
        match.grid(row=1, column=0, sticky="ew", pady=(0, 3))

        players = tk.Label(
            self.sidebar,
            textvariable=self.players_var,
            font=("Segoe UI", 10),
            anchor="w",
            padx=14,
            fg="#334155",
            bg="#ffffff",
            wraplength=290,
            justify="left",
        )
        players.grid(row=2, column=0, sticky="ew", pady=(0, 6))

        status = tk.Label(
            self.sidebar,
            textvariable=self.status_var,
            font=("Segoe UI", 10),
            anchor="w",
            padx=14,
            fg="#0f172a",
            bg="#ffffff",
            wraplength=290,
            justify="left",
        )
        status.grid(row=3, column=0, sticky="ew", pady=(0, 8))

        self.score_canvas = tk.Canvas(
            self.sidebar,
            bg="#ffffff",
            highlightthickness=0,
            yscrollincrement=24,
        )
        self.score_scrollbar = tk.Scrollbar(
            self.sidebar,
            orient="vertical",
            command=self.score_canvas.yview,
        )
        self.score_canvas.configure(yscrollcommand=self.score_scrollbar.set)
        self.score_canvas.grid(row=4, column=0, sticky="nsew", padx=(0, 0), pady=(0, 10))
        self.score_scrollbar.grid(row=4, column=1, sticky="ns", pady=(0, 10))

        self.score_frame = tk.Frame(self.score_canvas, bg="#ffffff")
        self.score_window = self.score_canvas.create_window(
            (0, 0),
            window=self.score_frame,
            anchor="nw",
        )
        self.score_frame.bind("<Configure>", self._on_score_frame_configure)
        self.score_canvas.bind("<Configure>", self._on_score_canvas_configure)
        self.score_canvas.bind("<Enter>", self._bind_score_mousewheel)
        self.score_canvas.bind("<Leave>", self._unbind_score_mousewheel)
        self.score_labels = []

        self.board_frame = tk.Frame(self.root, bg="#f8fafc")
        self.board_frame.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)

        self.canvas = tk.Canvas(self.board_frame, bg="#f8fafc", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_canvas_resize)

        self.closed = False
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.update()

    def close(self):
        self.closed = True
        self.root.destroy()

    def _exit_fullscreen(self, _event=None):
        self.root.attributes("-fullscreen", False)

    def wait_until_closed(self):
        if not self.closed:
            self.status_var.set(self.status_var.get() + " | close window to exit")
            self.root.mainloop()

    def show_new_match(
        self,
        game_number,
        player_one_name=None,
        player_two_name=None,
        scores=None,
        message="Starting new game",
    ):
        if self.closed:
            return
        self.game_number_var.set(f"Game number: {game_number}")
        if player_one_name and player_two_name:
            self.players_var.set(f"X: {player_one_name}    O: {player_two_name}")
        self._set_scores(scores, player_one_name, player_two_name)
        self.status_var.set(message)
        self.canvas.delete("all")
        self.current_board = initial_board(self.board_size)
        self._draw_board(self.current_board)
        self.root.update()
        if self.delay > 0:
            self.root.after(int(self.delay * 1000))

    def show_state(
        self,
        state,
        game_number=None,
        player_one_name=None,
        player_two_name=None,
        action=None,
        reward=None,
        winner=None,
        scores=None,
    ):
        if self.closed:
            return

        if game_number is not None:
            self.game_number_var.set(f"Game number: {game_number}")
        if player_one_name and player_two_name:
            self.players_var.set(f"X: {player_one_name}    O: {player_two_name}")
        self._set_scores(scores, player_one_name, player_two_name)

        player = state["current_player"]
        if winner is None:
            status = f"Turn: {'X' if player == 1 else 'O'}"
        elif winner == 0:
            status = "Draw"
        else:
            status = f"Winner: {'X' if winner == 1 else 'O'}"

        if action is not None:
            status += f" | {self._format_action(action)}"
        if reward is not None:
            status += f" | reward: {reward}"
        self.status_var.set(status)

        self.current_board = state["board"]
        self.board_size = len(self.current_board)
        self._draw_board(self.current_board)
        self.root.update()
        if self.delay > 0:
            self.root.after(int(self.delay * 1000))

    def _set_scores(self, scores, player_one_name=None, player_two_name=None):
        if not scores:
            return
        for label in self.score_labels:
            label.destroy()
        self.score_labels = []

        for rank, (name, stats) in enumerate(leaderboard_items(scores), start=1):
            color = "#334155"
            suffix = ""
            if name == player_one_name:
                color = "#2563eb"
                suffix = " (X)"
            elif name == player_two_name:
                color = "#dc2626"
                suffix = " (O)"

            label = tk.Label(
                self.score_frame,
                text=(
                    f"{rank}. {name}{suffix}: points={score(stats)}  "
                    f"wins={stats['wins']}  losses={stats['losses']}  "
                    f"draws={stats['draws']}"
                ),
                font=("Segoe UI", 10),
                anchor="w",
                padx=14,
                pady=3,
                fg=color,
                bg="#ffffff",
                wraplength=290,
                justify="left",
            )
            label.pack(fill="x")
            self.score_labels.append(label)

    def _on_score_frame_configure(self, _event):
        self.score_canvas.configure(scrollregion=self.score_canvas.bbox("all"))

    def _on_score_canvas_configure(self, event):
        self.score_canvas.itemconfigure(self.score_window, width=event.width)

    def _bind_score_mousewheel(self, _event):
        self.score_canvas.bind_all("<MouseWheel>", self._on_score_mousewheel)
        self.score_canvas.bind_all("<Button-4>", self._on_score_mousewheel)
        self.score_canvas.bind_all("<Button-5>", self._on_score_mousewheel)

    def _unbind_score_mousewheel(self, _event):
        self.score_canvas.unbind_all("<MouseWheel>")
        self.score_canvas.unbind_all("<Button-4>")
        self.score_canvas.unbind_all("<Button-5>")

    def _on_score_mousewheel(self, event):
        if getattr(event, "num", None) == 4:
            self.score_canvas.yview_scroll(-1, "units")
        elif getattr(event, "num", None) == 5:
            self.score_canvas.yview_scroll(1, "units")
        else:
            self.score_canvas.yview_scroll(int(-event.delta / 120), "units")

    def _format_action(self, action):
        remove, place = action
        if remove is None:
            return f"place {place}"
        return f"move {remove} -> {place}"

    def _on_canvas_resize(self, _event):
        self._draw_board(self.current_board)

    def _draw_board(self, board):
        self.canvas.delete("all")
        self.board_size = len(board)
        canvas_width = max(self.canvas.winfo_width(), 1)
        canvas_height = max(self.canvas.winfo_height(), 1)
        board_pixels = min(canvas_width, canvas_height)
        board_x = (canvas_width - board_pixels) / 2
        board_y = (canvas_height - board_pixels) / 2
        size = board_pixels / self.board_size

        for r in range(self.board_size):
            for c in range(self.board_size):
                x0 = board_x + c * size
                y0 = board_y + r * size
                x1 = x0 + size
                y1 = y0 + size
                self.canvas.create_rectangle(
                    x0,
                    y0,
                    x1,
                    y1,
                    fill="#ffffff",
                    outline="#cbd5e1",
                    width=2,
                )
                self._draw_piece(board[r][c], x0, y0, x1, y1)

    def _draw_piece(self, value, x0, y0, x1, y1):
        pad = max((x1 - x0) * 0.2, 10)
        width = max((x1 - x0) * 0.07, 4)
        if value == 1:
            self.canvas.create_line(
                x0 + pad,
                y0 + pad,
                x1 - pad,
                y1 - pad,
                fill="#2563eb",
                width=width,
                capstyle=tk.ROUND,
            )
            self.canvas.create_line(
                x1 - pad,
                y0 + pad,
                x0 + pad,
                y1 - pad,
                fill="#2563eb",
                width=width,
                capstyle=tk.ROUND,
            )
        elif value == -1:
            self.canvas.create_oval(
                x0 + pad,
                y0 + pad,
                x1 - pad,
                y1 - pad,
                outline="#dc2626",
                width=width,
            )
