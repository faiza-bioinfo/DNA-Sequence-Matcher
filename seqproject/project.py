def read_fasta(file_path):
    sequences = {}
    with open(file_path, 'r') as file:
        seq_id = ""
        seq = ""
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                if seq_id:
                    sequences[seq_id] = seq
                seq_id = line
                seq = ""
            else:
                seq += line
        if seq_id:
            sequences[seq_id] = seq
    return sequences


def similarity(seq1, seq2):
    length = min(len(seq1), len(seq2))
    match = 0
    for i in range(length):
        if seq1[i] == seq2[i]:
            match += 1
    return match / length if length > 0 else 0


def find_best_matches(query, sequences):
    results = []
    for seq_id, seq in sequences.items():
        score = similarity(query, seq)
        results.append((seq_id, score))
    
    results.sort(key=lambda x: x[1], reverse=True)
    return results


# 🔬 MAIN PROGRAM

print("🔬 DNA Sequence Matching Tool 🔬")
print("-----------------------------------")

file_path = "seq.fasta"

try:
    sequences = read_fasta(file_path)
except FileNotFoundError:
    print("❌ FASTA file not found. Check file name and location.")
    exit()

query = input("Enter DNA sequence: ").upper()

# ✅ Validation
if not query:
    print("❌ Please enter a valid DNA sequence")
    exit()

valid_chars = {'A', 'T', 'G', 'C'}
if not all(char in valid_chars for char in query):
    print("❌ Invalid DNA sequence. Use only A, T, G, C")
    exit()

# 🔍 Find matches
results = find_best_matches(query, sequences)

# 🎯 Output
print("\n🔍 Top Matches Found:")
print("-----------------------------------")

for seq_id, score in results:
    print(f"{seq_id} -> Similarity: {round(score, 2)}")

print("-----------------------------------")
print("✅ Analysis Complete")