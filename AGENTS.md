# Análisis Numérico

## Build and verify

- Build the whole book from the repo root, even for a single-chapter edit: the chapter `main.tex` files are fragments, their `\input` paths are root-relative, and references cross chapters.
- Use XeLaTeX (`fontspec` requires CMU Serif, CMU Sans Serif, and CMU Typewriter Text). Build in a temporary directory to avoid leaving LaTeX and `latexmk` artifacts in the repo:

  ```sh
  build=$(mktemp -d "${TMPDIR:-/tmp}/analisis-numerico.XXXXXX") &&
    for unit in chapters/unit_*; do mkdir -p "$build/$unit" || exit 1; done &&
    latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir="$build" main.tex
  ```

- Pre-create the unit subdirectories as above: `\include` writes `chapters/unit_*/main.aux` under the output directory. `main.bib` is absent from the repo; `latexmk` reports it and skips Biber, but still produces `main.pdf`.
- Figures in `chapters/unit_*/media/` are TikZ/PGFPlots source included by LaTeX. `aprr_least_square.py` is a standalone NumPy/SciPy fitting helper, not a build step.

## Editing the book

- Preserve the author's Spanish teaching voice: keep worked examples, guiding questions, and intermediate steps when correcting the math.
- In unit 1, `\varepsilon_x` is the signed error, `\lvert\varepsilon_x\rvert` the absolute error, and `\Delta_x` an absolute error bound. The circle marks relative bounds (`\rho_x^\circ`, `\delta_x^\circ`). Keep guaranteed bounds distinct from first-order estimates.
- Shared environments live in `styles/envs.tex`. `definition` and `definitionbox` are separate, independently numbered environments; style the one the chapter actually uses.
