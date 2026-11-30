# Combined manuscript

[PDF](paper.pdf) · [LaTeX entry point](paper.tex)

The first part develops the all-length construction from the [version 2.0.0 archive](https://doi.org/10.5281/zenodo.24690063). The second part incorporates the exact alphabet threshold and the classifications at lengths seven and eight from the [version 1.0.0 threshold archive](https://doi.org/10.5281/zenodo.24690071). The two archives are cited in the manuscript.

The cs.IT source package consists of the six `.tex` files directly in this directory. Run pdfLaTeX in their directory three times to resolve forward references.

```sh
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
```

From the repository root, run the construction checks:

```sh
python verify.py
python audit_main.py
python markers.py 2 1448 --compare
python uniform.py --self-test
python uniform.py 256 4096
python length-seven/verify.py
(cd formal && lean -DwarningAsError=true MarkerNonOverlap.lean)
```

From this directory, run the threshold certificates and finite classifications:

```sh
python checks/exception_tables.py
python checks/check_threshold.py
python checks/verify_bridge.py
python checks/independent/finite_bridge.py
python checks/independent/residue_check.py
python checks/length-seven/verify.py
python checks/length-seven/exhaustive.py
python checks/length-eight/verify.py
python checks/length-eight/crosscheck.py
```

The first command enumerates every lower split below the proved thresholds and checks all fourteen table witnesses. The remaining threshold scripts come from the [threshold repository revision used for the integration](https://github.com/Crazykimwipe/non-overlapping-code-thresholds/tree/1909c5579455db400b2cd8293e9349d76452e7fb). The same scripts are present in its archived release.
