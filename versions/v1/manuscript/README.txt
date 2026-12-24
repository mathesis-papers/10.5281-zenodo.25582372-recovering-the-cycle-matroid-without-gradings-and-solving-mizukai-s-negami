Recovering the cycle matroid without gradings and solving Mizukai's Negami comparison problem
Haobo Ma and Wenlin Zhang, CC BY 4.0

Build the note with Tectonic 0.17.0 by running tectonic note.tex.
Alternatively, run pdflatex note.tex twice. The bibliography is inline.

Run python3 check.py with Python 3.9 or later and assertions enabled.
The script compares the edge lists with a transcription of Figure A.2
in Anna de Mier Vinué's 2003 thesis (reference [1], printed page 102).
It compares the two contracted edge multisets, counts all 8192 spanning
subsets per graph by the three exponents, and checks all extensions
of rank-two triples by an outside edge. Each graph gives 28 nonzero
coefficients, 545 spanning trees, seven triangles and 70 distinct
rank-three products. The triangles cover 11 edges on the left and
12 on the right.

The note links the Lean declarations for the polynomial equality
and the rank/edge-bigraded distinction of this pair. The general
reconstruction and the ungraded distinction have written proofs.
