# gh_analysis.py
# Analysis of GH1 sequences across species:
# Human, Chimpanzee, Crocodile, Python
# Computes pairwise similarity (using pairwise2) and visualizes it as a heatmap

# ---- Step 1: Import necessary libraries ----
from Bio import SeqIO, pairwise2
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ---- Step 2: Load GH sequences from FASTA file ----
# Make sure the path matches your file location
fasta_file = r"C:\gh_comparison\data\gh_sequences.fasta"

# Parse sequences into a dictionary: {sequence ID: sequence string}
sequences = {record.id: str(record.seq) for record in SeqIO.parse(fasta_file, "fasta")}
names = list(sequences.keys())

# Optional: Preview the first 50 amino acids of each sequence
for name, seq in sequences.items():
    print(name, seq[:50], '...')

# ---- Step 3: Compute pairwise similarity using pairwise2.globalxx ----
# This produces a similarity score between 0 and 1, consistent with original results
similarity_matrix = np.zeros((len(names), len(names)))

for i, seq1_id in enumerate(names):
    for j, seq2_id in enumerate(names):
        seq1 = sequences[seq1_id]
        seq2 = sequences[seq2_id]
        alignments = pairwise2.align.globalxx(seq1, seq2)
        similarity_matrix[i, j] = alignments[0].score / max(len(seq1), len(seq2))

# Print the similarity matrix
print("\nPairwise similarity matrix (0 = no match, 1 = identical):")
for i, name1 in enumerate(names):
    row = [f"{similarity_matrix[i,j]:.2f}" for j in range(len(names))]
    print(f"{name1}\t" + "\t".join(row))

# ---- Step 4: Visualize similarity matrix as a heatmap ----
plt.figure(figsize=(8,6))
sns.heatmap(similarity_matrix, annot=True, fmt=".2f",
            xticklabels=names, yticklabels=names,
            cmap="YlGnBu", cbar_kws={'label': 'Similarity'})
plt.title("Pairwise GH1 Sequence Similarity")
plt.tight_layout()

# Save heatmap as a PNG
output_image = r"C:\gh_comparison\data\gh_similarity_heatmap.png"
plt.savefig(output_image, dpi=300)
plt.show()
