import tkinter as tk
from tkinter import messagebox


def read_fasta(file_path):
    sequences = []
    current_seq = ""

    try:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip()
                if line.startswith(">"):
                    if current_seq:
                        sequences.append(current_seq)
                        current_seq = ""
                else:
                    current_seq += line

            if current_seq:
                sequences.append(current_seq)

    except FileNotFoundError:
        messagebox.showerror("Error", "FASTA file not found!")
        return []

    return sequences


def calculate_similarity(seq1, seq2):
    length = min(len(seq1), len(seq2))
    matches = 0

    for i in range(length):
        if seq1[i] == seq2[i]:
            matches += 1

    return matches / length if length > 0 else 0


def find_top_matches(query, sequences):
    results = []

    for seq in sequences:
        score = calculate_similarity(query, seq)
        results.append((seq, score))

    results.sort(key=lambda x: x[1], reverse=True)

    return results[:3]


def is_valid_dna(sequence):
    for char in sequence:
        if char not in "ATGC":
            return False
    return True


def run_match():
    query = entry.get().upper()

    if not is_valid_dna(query):
        messagebox.showerror("Error", "Invalid DNA sequence!")
        return

    sequences = read_fasta("seq.fasta")

    if not sequences:
        return

    matches = find_top_matches(query, sequences)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, "Top Matches:\n\n")

    for i, (seq, score) in enumerate(matches, 1):
        output_text.insert(tk.END, f"{i}. {seq}\nScore: {score:.2f}\n\n")


# 🎨 GUI WINDOW
root = tk.Tk()
root.title("DNA Sequence Matcher")
root.geometry("500x400")

# Label
label = tk.Label(root, text="Enter DNA Sequence:", font=("Arial", 12))
label.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=40)
entry.pack(pady=5)

# Button
button = tk.Button(root, text="Find Match", command=run_match)
button.pack(pady=10)

# Output box
output_text = tk.Text(root, height=10, width=50)
output_text.pack(pady=10)

# Run GUI
root.mainloop()