"""Convert '# %%' percent-format scripts to Jupyter notebooks and execute them.
Usage (from repo root): python tools/py2nb.py 06_Notebooks/scripts/*.py"""
import sys, re, pathlib
import nbformat
from nbclient import NotebookClient


def convert(path):
    text = pathlib.Path(path).read_text()
    cells = []
    for chunk in re.split(r"^# %%", text, flags=re.M)[1:]:
        header, _, body = chunk.partition("\n")
        if header.strip().startswith("[markdown]"):
            md = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.strip("\n").splitlines())
            cells.append(nbformat.v4.new_markdown_cell(md))
        else:
            cells.append(nbformat.v4.new_code_cell(body.strip("\n")))
    nb = nbformat.v4.new_notebook(cells=cells)
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    return nb


if __name__ == "__main__":
    for p in map(pathlib.Path, sys.argv[1:]):
        out = p.parent.parent / (p.stem + ".ipynb")
        nb = convert(p)
        NotebookClient(nb, timeout=900, kernel_name="python3",
                       resources={"metadata": {"path": str(p.parent.parent)}}).execute()
        nbformat.write(nb, out)
        print("executed ->", out)
