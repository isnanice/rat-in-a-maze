import time
import os

class Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"


class RatInMaze:
    DIRECTIONS = [
        (-1,  0, "Atas  ↑"),
        ( 0,  1, "Kanan →"),
        ( 1,  0, "Bawah ↓"),
        ( 0, -1, "Kiri  ←"),
    ]

    def __init__(self, maze, start=None, end=None, visualize=True, delay=0.3):
        self.maze      = maze
        self.n         = len(maze)
        self.m         = len(maze[0])
        self.start     = start if start else (0, 0)
        self.end       = end   if end   else (self.n - 1, self.m - 1)
        self.visualize = visualize
        self.delay     = delay
        self.solution  = [[None] * self.m for _ in range(self.n)]
        self.step_count      = 0
        self.backtrack_count = 0

        self.rat_frames = ["🐭", "🐁"]
        self.frame_index = 0

    def _is_valid(self, row, col):
        return (
            0 <= row < self.n and
            0 <= col < self.m and
            self.maze[row][col] == 1 and
            self.solution[row][col] is None
        )

    def _clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def _render(self, current=None, message="", found=False):
        print(f"\n{Color.BOLD}{'─'*40}{Color.RESET}")
        print(f"{Color.BOLD}   RAT IN A MAZE — Backtracking{Color.RESET}")
        print(f"{'─'*40}")

        for r in range(self.n):
            row_str = "  "
            for c in range(self.m):
                if (r, c) == self.start:
                    row_str += f"{Color.BOLD}{Color.GREEN} S {Color.RESET}"
                elif (r, c) == self.end:
                    row_str += f"{Color.BOLD}{Color.YELLOW} E {Color.RESET}"
                elif (r, c) == current:
                    rat = self.rat_frames[self.frame_index]
                    row_str += f"{Color.BOLD}{Color.CYAN} {rat} {Color.RESET}"
                elif self.solution[r][c] == 1:
                    row_str += f"{Color.GREEN} * {Color.RESET}"
                elif self.solution[r][c] == 0:
                    row_str += f"{Color.RED} x {Color.RESET}"
                elif self.maze[r][c] == 0:
                    row_str += f"{Color.GRAY}███{Color.RESET}"
                else:
                    row_str += f"{Color.WHITE} · {Color.RESET}"
            print(row_str)

        print(f"\n  {Color.CYAN}Posisi saat ini : {current}{Color.RESET}")
        print(f"  {Color.GREEN}Langkah        : {self.step_count}{Color.RESET}")
        print(f"  {Color.RED}Backtrack       : {self.backtrack_count}{Color.RESET}")

        if message:
            color = Color.GREEN if found else Color.YELLOW
            print(f"\n  {color}{message}{Color.RESET}")

        print(f"\n  {Color.GRAY}Legenda: S=Start  E=Exit  🐭=Tikus  *=Jalur  x=Backtrack  ███=Tembok{Color.RESET}\n")

        self.frame_index = (self.frame_index + 1) % len(self.rat_frames)

    def solve(self, row=None, col=None):
        if row is None:
            row, col = self.start

        if (row, col) == self.end:
            self.solution[row][col] = 1
            self.step_count += 1
            if self.visualize:
                self._clear()
                self._render(
                    current=(row, col),
                    message="✅  SOLUSI DITEMUKAN! Tikus berhasil keluar!",
                    found=True
                )
            return True

        self.solution[row][col] = 1
        self.step_count += 1

        if self.visualize:
            self._clear()
            self._render(
                current=(row, col),
                message=f"Mencoba posisi ({row}, {col})..."
            )
            time.sleep(self.delay)

        for dr, dc, nama in self.DIRECTIONS:
            nr, nc = row + dr, col + dc
            if self._is_valid(nr, nc):
                if self.visualize:
                    self._clear()
                    self._render(
                        current=(row, col),
                        message=f"Mencoba arah {nama} → ({nr}, {nc})"
                    )
                    time.sleep(self.delay)

                if self.solve(nr, nc):
                    return True

        self.solution[row][col] = 0
        self.backtrack_count += 1

        if self.visualize:
            self._clear()
            self._render(
                current=(row, col),
                message=f"⚠  Jalan buntu di ({row}, {col}), backtrack!"
            )
            time.sleep(self.delay)

        return False

    def print_solution(self):
        print(f"\n{Color.BOLD}{'═'*40}{Color.RESET}")
        print(f"{Color.BOLD}   SOLUSI AKHIR{Color.RESET}")
        print(f"{'═'*40}\n")
        for r in range(self.n):
            row_str = "  "
            for c in range(self.m):
                if (r, c) == self.start:
                    row_str += f"{Color.BOLD}{Color.GREEN} S {Color.RESET}"
                elif (r, c) == self.end:
                    row_str += f"{Color.BOLD}{Color.YELLOW} E {Color.RESET}"
                elif self.solution[r][c] == 1:
                    row_str += f"{Color.GREEN} * {Color.RESET}"
                elif self.maze[r][c] == 0:
                    row_str += f"{Color.GRAY}███{Color.RESET}"
                else:
                    row_str += f"{Color.WHITE} · {Color.RESET}"
            print(row_str)

        print(f"\n  {Color.GREEN}Total langkah : {self.step_count}{Color.RESET}")
        print(f"  {Color.RED}Total backtrack: {self.backtrack_count}{Color.RESET}")
        print(f"\n  {Color.GRAY}S=Start  E=Exit  *=Jalur Solusi  ███=Tembok{Color.RESET}\n")


MAZE_EASY = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [0, 1, 1, 1],
]

MAZE_MEDIUM = [
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 1],
]

MAZE_HARD = [
    [1, 1, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 1, 1, 0, 1, 1],
]

MAZE_IMPOSSIBLE = [
    [1, 0, 0],
    [0, 0, 0],
    [0, 0, 1],
]

MAZES = {
    "1": ("Easy   (4×4)", MAZE_EASY,   (0, 0), (3, 3)),
    "2": ("Medium (5×5)", MAZE_MEDIUM, (0, 0), (4, 4)),
    "3": ("Hard   (6×6)", MAZE_HARD,   (0, 0), (5, 5)),
    "4": ("Impossible", MAZE_IMPOSSIBLE, (0, 0), (2, 2)),
}


def main():
    print(f"\n{Color.BOLD}{Color.CYAN}{'═'*45}{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}   RAT IN A MAZE{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}{'═'*45}{Color.RESET}\n")

    print("  Pilih level labirin:")
    for k, (label, _, _, _) in MAZES.items():
        print(f"    [{k}] {label}")
    choice = input("\n  Masukkan pilihan (1/2/3/4): ").strip()

    if choice not in MAZES:
        print(f"\n{Color.BOLD}{Color.RED}  ❌  Pilihan tidak valid! Program dihentikan.{Color.RESET}\n")
        return

    label, maze, start, end = MAZES[choice]

    print("\n  Mode tampilan:")
    print("    [1] Animasi langkah demi langkah")
    print("    [2] Langsung tampilkan solusi akhir")
    mode = input("\n  Pilihan (1/2): ").strip()
    visualize = (mode != "2")

    delay = 0.3
    if visualize:
        try:
            d = input("  Kecepatan animasi (default 0.3): ").strip()
            delay = float(d) if d else 0.3
        except ValueError:
            delay = 0.3

    solver = RatInMaze(maze, start=start, end=end, visualize=visualize, delay=delay)

    print(f"\n{Color.YELLOW}  Menjalankan algoritma backtracking untuk maze {label}...{Color.RESET}\n")
    time.sleep(1)

    found = solver.solve()

    if found:
        solver.print_solution()
        print(f"{Color.BOLD}{Color.GREEN}  ✅  Tikus berhasil keluar dari labirin!{Color.RESET}\n")
    else:
        print(f"\n{Color.BOLD}{Color.RED}  ❌  Tidak ada jalur keluar dari labirin ini!{Color.RESET}\n")


if __name__ == "__main__":
    main()