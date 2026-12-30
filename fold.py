import matplotlib.pyplot as plt

def build_fold(sequence, moves):
    if len(sequence) != len(moves) + 1:
        raise ValueError("Length of moves must be one less than length of sequence.")
    positions = []
    occupied = {}
    for i in range(len(sequence)):
        if i == 0:
            positions = [(0, 0)]
            occupied[(0, 0)] = 0
        else:
            if moves[i - 1] == "U":
                new_position = (positions[-1][0], positions[-1][1] + 1)
            elif moves[i - 1] == "D":
                new_position = (positions[-1][0], positions[-1][1] - 1)
            elif moves[i - 1] == "L":
                new_position = (positions[-1][0] - 1, positions[-1][1])
            elif moves[i - 1] == "R":
                new_position = (positions[-1][0] + 1, positions[-1][1])
            else:
                raise ValueError(f"Invalid move: {moves[i - 1]}. Must be one of 'U', 'D', 'L', 'R'.")

            if new_position in occupied:
                raise ValueError(f"Position {new_position} is already occupied.")
            positions.append(new_position)
            occupied[new_position] = i

    return positions, occupied

def neighbours(position):
    return [(position[0] + 1, position[1]), (position[0] - 1, position[1]), (position[0], position[1] + 1), (position[0], position[1] - 1)]

def contacts(sequence, positions, occupied):
    found = []
    for i in positions:
        if sequence[occupied[i]] == "H":
            for neighbour in neighbours(i):
                if neighbour in occupied and sequence[occupied[neighbour]] == "H" and not (occupied[neighbour] == occupied[i] + 1 or occupied[neighbour] == occupied[i] - 1):
                    if occupied[i] < occupied[neighbour]:
                        found.append((occupied[i], occupied[neighbour]))
    return found


def energy(sequence, positions, occupied):
    return -len(contacts(sequence, positions, occupied))


def plot_fold(sequence, positions, occupied, filename="fold.png"):
    """Draw a fold and save it as an image. Stores nothing."""
    found = contacts(sequence, positions, occupied)
    xs, ys = zip(*positions)
    colours = ["#D9692E" if s == "H" else "#2A7C88" for s in sequence]

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(xs, ys, color="#1A2524", linewidth=2, zorder=1)          # chain
    for i, j in found:                                                # contacts
        (x1, y1), (x2, y2) = positions[i], positions[j]
        ax.plot([x1, x2], [y1, y2], color="#D9692E", linestyle=":", linewidth=2, zorder=2)
    ax.scatter(xs, ys, c=colours, s=300, zorder=3, edgecolors="white")  # beads
    for i, (x, y) in enumerate(positions):
        ax.text(x, y, str(i), color="white", ha="center", va="center", fontsize=8, zorder=4)

    ax.set_xlim(min(xs) - 0.6, max(xs) + 0.6)
    ax.set_ylim(min(ys) - 0.6, max(ys) + 0.6)
    
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"{sequence}   E = {-len(found)}")
    fig.savefig(filename, dpi=150, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    positions, occupied = build_fold("HPPHHPPH", "RRRULLL")
    plot_fold("HPPHHPPH", positions, occupied, "slide_example.png")