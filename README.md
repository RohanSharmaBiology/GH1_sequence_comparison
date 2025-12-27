# GH1 Sequence Comparison Across Species

## Project Description
This project analyzes the Growth Hormone 1 (GH1) sequences of four species:  
- Human (*Homo sapiens*)  
- Chimpanzee (*Pan troglodytes*)  
- New Guinea Crocodile (*Crocodylus novaeguineae*)  
- Burmese Python (*Python bivittatus*)  

The goal is to compare GH1 sequences across these species, highlighting differences between **determinate growers** (humans and chimpanzees) and **indeterminate growers** (crocodiles and pythons). Pairwise sequence similarity is calculated and visualized using a heatmap.

---

## Dependencies
This project requires Python 3.x and the following libraries:

- [Biopython](https://biopython.org/)  
- [NumPy](https://numpy.org/)  
- [Matplotlib](https://matplotlib.org/)  
- [Seaborn](https://seaborn.pydata.org/)  

You can install them with:

```bash
pip install biopython numpy matplotlib seaborn

How to Run

Place the following files in the same folder:

gh_sequences.fasta (FASTA file containing GH1 sequences)

gh_analysis.py (Python analysis script)

Open a terminal or command prompt in that folder.

Run the script:

python gh_analysis.py


The script will:

Print the pairwise similarity matrix in the console

Generate and display a heatmap of sequence similarity

Save the heatmap as gh_similarity_heatmap.png in the same folder

Outputs

Pairwise similarity matrix: numeric similarity scores between 0 and 1

Heatmap image (gh_similarity_heatmap.png): visual representation of sequence similarity

Notes

The sequences were obtained from UniProt and NCBI databases.

This analysis uses pairwise global alignment to compute similarity.

The project highlights evolutionary differences in GH1 across species with different growth patterns.

Author

Rohan Sharma