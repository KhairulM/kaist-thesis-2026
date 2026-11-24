"""Bold the best value per column within each metric block of the Chapter 4 comparison tables (idempotent).

Best = highest for J / capture rate, lowest for exploitability, crash rate and capture time.
Run: python3 -I bold_tables.py  (edits ../Latex/Thesis/results.tex in place)
"""
import os
import re

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Latex/Thesis/results.tex")
TABLES = ("tab:switch", "tab:gen", "tab:exploit", "tab:switch-dir")
NOTE = (" Bold: best value in each column of each block (the highest J or capture rate, or the lowest exploitability, "
        "crash rate or capture time).")
LOWER = ("time", "Time", "exploit", "Own rules", "Lure", "Single-rules", "crash")
NUM = re.compile(r"[-+]?\d+\.\d+")


def _strip(cell):
    return cell.replace("\\mathbf{", "").replace("\\textbf{", "").replace("}", "") if "bf{" in cell else cell


def _value(cell):
    m = NUM.search(cell)
    return float(m.group()) if m else None


def _bold(cell):
    cell = _strip(cell)
    m = NUM.search(cell)
    if "$" in cell:
        return cell[:m.start()] + "\\mathbf{" + m.group() + "}" + cell[m.end():]
    return cell[:m.start()] + "\\textbf{" + m.group() + "}" + cell[m.end():]


def process_table(body, label):
    lines = body.split("\n")
    rows = []          # (line index, cells, group key, lower_is_better)
    group, metric = 0, ""
    for i, line in enumerate(lines):
        if "\\hline" in line:
            group += 1
            continue
        if "&" not in line or "\\\\" not in line or "multicolumn" in line:
            continue
        cells = [c.strip() for c in line.split("\\\\")[0].split("&")]
        if len(cells) < 6 or any("Seed 0" in c for c in cells):
            continue
        if cells[1] == "Difference":
            continue
        first = cells[0]
        if first and not first.startswith("("):
            metric = first
        key_metric = metric
        if label == "tab:switch-dir":
            key_metric = cells[1].split(",")[0]
        key = (group, key_metric)
        rows.append((i, cells, key, any(w in key_metric for w in LOWER)))
    for key in sorted({r[2] for r in rows}):
        block = [r for r in rows if r[2] == key]
        lower = block[0][3]
        for col in range(len(block[0][1]) - 4, len(block[0][1])):
            vals = [_value(_strip(r[1][col])) for r in block]
            if any(v is None for v in vals) or len(block) < 2:
                continue
            best = min(vals) if lower else max(vals)
            for r, v in zip(block, vals):
                r[1][col] = _bold(r[1][col]) if v == best else _strip(r[1][col])
    for i, cells, _, _ in rows:
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
        lines[i] = indent + " & ".join(cells) + " \\\\"
    return "\n".join(lines)


def main():
    s = open(TEX).read()
    for label in TABLES:
        start = s.index("\\label{" + label + "}")
        cap = s.rindex("\\caption[", 0, start)
        cap_end = s.index("}\n", s.index("]{", cap))
        if NOTE.strip() not in s[cap:cap_end]:
            s = s[:cap_end] + NOTE + s[cap_end:]
        start = s.index("\\label{" + label + "}")
        t0 = s.index("\\begin{tabular}", start)
        t1 = s.index("\\end{tabular}", t0)
        s = s[:t0] + process_table(s[t0:t1], label) + s[t1:]
    open(TEX, "w").write(s)


if __name__ == "__main__":
    main()
