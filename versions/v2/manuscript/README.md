# Karttunen's convolution conjecture for fourth-power-free divisors

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is in the TeX file.

The first linked Lean file proves the A252505 convolution (`result`) and the unit-fraction count identities (`unit_fraction_count` and `unit_fraction_divisor_formula`). The second linked Lean file proves the two A369255 convolutions (`result`). The prime-power series proofs and extension to all exponents `m >= 2` are written arguments. Running `python3 check.py` checks the A252505 convolution and its inverse relations, both A369255 identities, and the extension for `2 <= m <= 8`, all for `1 <= n <= 4096`.

The note is licensed CC BY 4.0.
