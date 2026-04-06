import tkinter as tk
from tkinter import simpledialog, messagebox

# ---------- CONSTANTS ----------
SMALL_BLIND = 500
BIG_BLIND = 1000
STARTING_STACK = 10000

BG_MAIN = "#0f172a"
BG_PANEL = "#020617"
BG_PLAYER = "#1e293b"
BG_ACTIVE = "#14532d"
GREEN_POT = "#166534"
GOLD = "#facc15"
BLUE = "#38bdf8"
RED = "#ef4444"

BTN_RAISE = "#2563eb"
BTN_CALL = "#0284c7"
BTN_CHECK = "#16a34a"
BTN_FOLD = "#b91c1c"
BTN_WIN = "#facc15"
BTN_DISABLED = "#1e293b"


class PokerSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Texas Hold'em Poker Manager")
        self.root.geometry("1200x900")
        self.root.configure(bg=BG_MAIN)

        self.players = []
        self.current_bets = {}
        self.pot = 0
        self.max_bet = 0
        self.dealer_index = 0
        self.turn_index = None
        self.round_count = 0
        self.hand_active = False

        # image references
        self.royal_small = None
        self.royal_large = None

        self.create_ui()

    # ---------- UI ----------
    def create_ui(self):
        sidebar = tk.Frame(self.root, bg=BG_PANEL, width=300)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="POKER TABLE",
                 fg=GOLD, bg=BG_PANEL,
                 font=("Impact", 18)).pack(pady=20)

        self.add_btn = tk.Button(
            sidebar, text="+ ADD PLAYER",
            bg="#334155", fg="white",
            command=self.add_player
        )
        self.add_btn.pack(fill="x", padx=20, pady=5)

        tk.Button(sidebar, text="START HAND",
                  bg=BTN_RAISE, fg="white",
                  command=self.start_hand).pack(fill="x", padx=20, pady=5)

        tk.Button(sidebar, text="END SESSION",
                  bg="#dc2626", fg="white",
                  command=self.root.destroy).pack(fill="x", padx=20, pady=20)

        # ---------- ROYAL FLUSH IMAGE ----------
        tk.Label(sidebar, text="ROYAL FLUSH",
                 fg=GOLD, bg=BG_PANEL,
                 font=("Arial", 12, "bold")).pack(pady=(10, 5))

        try:
            self.royal_small = tk.PhotoImage(
                file="royal_flush.png"
            ).subsample(3, 3)
            self.royal_large = tk.PhotoImage(file="royal_flush.png")

            img = tk.Label(
                sidebar,
                image=self.royal_small,
                bg=BG_PANEL,
                cursor="hand2"
            )
            img.pack(pady=5)
            img.bind("<Button-1>", self.expand_image)

        except Exception:
            box = tk.Frame(
                sidebar,
                bg="#1e293b",
                width=220,
                height=120,
                highlightbackground=GOLD,
                highlightthickness=2
            )
            box.pack(pady=10)
            box.pack_propagate(False)

            tk.Label(
                box,
                text="ROYAL FLUSH\nA♠ K♠ Q♠ J♠ 10♠",
                fg=GOLD,
                bg="#1e293b",
                font=("Arial", 10, "bold"),
                justify="center"
            ).pack(expand=True)

        # ---------- MAIN ----------
        self.main = tk.Frame(self.root, bg=BG_MAIN)
        self.main.pack(side="right", fill="both", expand=True)

        self.round_label = tk.Label(
            self.main,
            text="HAND #0",
            fg=GOLD,
            bg=BG_MAIN,
            font=("Arial", 16, "bold")
        )
        self.round_label.pack(pady=(10, 5))

        pot_frame = tk.Frame(self.main, bg=GREEN_POT, pady=15)
        pot_frame.pack(fill="x", pady=10)

        tk.Label(pot_frame, text="MAIN POT",
                 fg="#bbf7d0", bg=GREEN_POT).pack()

        self.pot_label = tk.Label(
            pot_frame, text="0",
            fg="white", bg=GREEN_POT,
            font=("Courier", 40, "bold")
        )
        self.pot_label.pack()

        self.player_container = tk.Frame(self.main, bg=BG_MAIN)
        self.player_container.pack(fill="both", expand=True)

    # ---------- IMAGE POPUP ----------
    def expand_image(self, event=None):
        if not self.royal_large:
            return
        top = tk.Toplevel(self.root)
        top.title("Royal Flush")
        top.configure(bg="black")
        tk.Label(top, image=self.royal_large,
                 bg="black").pack(padx=10, pady=10)

    # ---------- PLAYER ----------
    def add_player(self):
        if self.hand_active:
            messagebox.showwarning(
                "Hand in progress",
                "Cannot add players during a hand."
            )
            return

        name = simpledialog.askstring("Player", "Enter player name:")
        if name:
            self.players.append({
                "name": name,
                "balance": STARTING_STACK,
                "role": "",
                "folded": False
            })
            self.refresh()

    # ---------- START HAND ----------
    def start_hand(self):
        if len(self.players) < 2:
            return

        self.hand_active = True
        self.add_btn.config(state="disabled")

        self.round_count += 1
        self.round_label.config(text=f"HAND #{self.round_count}")

        self.pot = 0
        self.max_bet = 0
        self.current_bets = {i: 0 for i in range(len(self.players))}

        for p in self.players:
            p["role"] = ""
            p["folded"] = False

        d = self.dealer_index % len(self.players)
        sb = (d + 1) % len(self.players)
        bb = (d + 2) % len(self.players)

        self.players[d]["role"] = "D"
        self.post_blind(sb, SMALL_BLIND, "SB")
        self.post_blind(bb, BIG_BLIND, "BB")

        self.turn_index = (bb + 1) % len(self.players)
        self.dealer_index += 1
        self.refresh()

    def post_blind(self, idx, amt, role):
        blind = min(amt, self.players[idx]["balance"])
        self.players[idx]["balance"] -= blind
        self.current_bets[idx] = blind
        self.pot += blind
        self.max_bet = max(self.max_bet, blind)
        self.players[idx]["role"] = role

    # ---------- ACTIONS ----------
    def call(self, idx):
        if idx != self.turn_index:
            return
        to_call = self.max_bet - self.current_bets[idx]
        if to_call <= 0:
            return
        amt = min(to_call, self.players[idx]["balance"])
        self.players[idx]["balance"] -= amt
        self.current_bets[idx] += amt
        self.pot += amt
        self.advance_turn()

    def raise_bet(self, idx):
        if idx != self.turn_index:
            return
        to_call = self.max_bet - self.current_bets[idx]
        raise_amt = simpledialog.askinteger(
            "Raise", f"Call {to_call} then raise by:", minvalue=1
        )
        if raise_amt is None:
            return
        total = min(to_call + raise_amt, self.players[idx]["balance"])
        self.players[idx]["balance"] -= total
        self.current_bets[idx] += total
        self.pot += total
        self.max_bet = self.current_bets[idx]
        self.advance_turn()

    def fold(self, idx):
        if idx == self.turn_index:
            self.players[idx]["folded"] = True
            self.advance_turn()

    # ---------- TURN ----------
    def advance_turn(self):
        active = [i for i, p in enumerate(self.players) if not p["folded"]]

        if len(active) <= 1:
            self.turn_index = None
            self.hand_active = False
            self.add_btn.config(state="normal")
            self.refresh()
            return

        for _ in range(len(self.players)):
            self.turn_index = (self.turn_index + 1) % len(self.players)
            if not self.players[self.turn_index]["folded"]:
                break

        self.refresh()

    # ---------- WINNER ----------
    def declare_winner(self, idx):
        self.players[idx]["balance"] += self.pot
        self.pot = 0
        self.hand_active = False
        self.turn_index = None
        self.add_btn.config(state="normal")
        self.refresh()

    # ---------- REFRESH ----------
    def refresh(self):
        self.pot_label.config(text=f"{self.pot:,}")

        for w in self.player_container.winfo_children():
            w.destroy()

        for i, p in enumerate(self.players):
            bg = BG_ACTIVE if i == self.turn_index else BG_PLAYER

            f = tk.Frame(self.player_container, bg=bg, pady=6)
            f.pack(fill="x", padx=10, pady=4)

            tk.Label(f, text=f"{p['name']} {p['role']}",
                     fg=GOLD if p["role"] == "D" else "white",
                     bg=bg, width=22, anchor="w").pack(side="left", padx=10)

            tk.Label(f, text=f"{p['balance']:,}",
                     fg=BLUE, bg=bg, width=12).pack(side="left")

            tk.Label(f, text=f"BET {self.current_bets.get(i,0)}",
                     fg=GOLD, bg=bg, width=10).pack(side="left")

            tk.Button(f, text="CALL",
                      bg=BTN_CALL if i == self.turn_index else BTN_DISABLED,
                      fg="white",
                      state="normal" if i == self.turn_index else "disabled",
                      command=lambda i=i: self.call(i)).pack(side="left", padx=2)

            tk.Button(f, text="RAISE",
                      bg=BTN_RAISE if i == self.turn_index else BTN_DISABLED,
                      fg="white",
                      state="normal" if i == self.turn_index else "disabled",
                      command=lambda i=i: self.raise_bet(i)).pack(side="left", padx=2)

            tk.Button(f, text="FOLD",
                      bg=BTN_FOLD if i == self.turn_index else BTN_DISABLED,
                      fg="white",
                      state="normal" if i == self.turn_index else "disabled",
                      command=lambda i=i: self.fold(i)).pack(side="left", padx=2)

            tk.Button(f, text="WINNER",
                      bg=BTN_WIN, fg="black",
                      command=lambda i=i: self.declare_winner(i)).pack(side="right", padx=10)


# ---------- RUN ----------
if __name__ == "__main__":
    root = tk.Tk()
    PokerSystem(root)
    root.mainloop()
