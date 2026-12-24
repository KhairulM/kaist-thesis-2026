"""Rebuild the defense flight table and TikZ traces from the supplied log directory.
Usage: python analysis/defense_flights.py PATH_TO_DEFENSE_DEMO
"""
from pathlib import Path
import csv
import json
import sys

L = Path(sys.argv[1])
target = Path(__file__).resolve().parents[1]
F = sorted(L.glob("2026-12-15_*.json"))
notes = [s.strip() for s in (L / "CF Defense Demo 15 december flights").read_text(
    encoding="utf-8-sig").splitlines() if s.strip()]
M = [f for f in F if int(f.name[11:13]) >= 12]
assert len(F) == 47 and len(M) == len(notes) == 28

def name(p):
    for marker, label in (("scripted", "APF"), ("plain", "Plain"), ("F25", "AMSPBH"),
                          ("F27", "Luring"), ("estimator_rls", "AEN + RLS"), ("D4", "AEN + RLS")):
        if marker in p:
            return label
    raise ValueError(p)

def classify(label):
    if not label:
        return ""
    if "mocap" in label:
        return "safety_stop"
    return {"captured": "capture", "evader left": "evader_oob",
            "evader crashed": "evader_crash", "pursuer crashed": "pursuer_crash",
            "pursuer flip": "pursuer_crash"}[label]

records, traces = [], []
review = dict(zip(M, notes))
for f in F:
    note = review.get(f, "")
    q = json.loads(f.read_text(encoding="utf-8"))
    with f.with_suffix(".csv").open(encoding="utf-8-sig", newline="") as fp:
        rows = list(csv.DictReader(fp))
    assert q["capture_radius"] == 0.125 and q["control_dt"] == 0.02
    ev = " -> ".join(name(k) for k in q["evader"].split("-to-"))
    p = name(q["pursuer"])
    if note:
        assert note.startswith(p + " vs " + ev + " (")
    label = note.split("(")[1].split(")")[0] if note else ""
    sw = next((t for t in rows if t["evader_policy"] != rows[0]["evader_policy"]), None)
    assert bool(sw) == (" -> " in ev)
    records.append(dict(flight=f.name[:19], pursuer=p, pursuer_artifact=q["pursuer"],
                        evader=ev, selected=int(note.endswith("*")), observed=label,
                        classified=classify(label), controller=q["outcome"], reason=q["outcome_detail"],
                        samples=len(rows), last_t=rows[-1]["t"] if rows else "",
                        switch_s=sw["t"] if sw else "", switch_z_m=sw["evader_z"] if sw else "",
                        switch_vz_mps=sw["evader_vz"] if sw else "",
                        switch_distance_m=sw["distance"] if sw else ""))
    if sw:
        traces.append((p, ev, rows))

assert len(traces) == 14 and sum(r["selected"] for r in records) == 10
assert sum(r["classified"] != r["controller"] for r in records if r["observed"]) == 3
with (target / "analysis/flight_records.csv").open("w", encoding="utf-8", newline="") as fp:
    writer = csv.DictWriter(fp, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

tex = [r"\begin{tikzpicture}[x=1.68cm,y=2.55cm,font=\footnotesize]"]
for i, title in enumerate(("Plain to Luring", "Luring to Plain")):
    tex.append(r"\begin{scope}[xshift=" + str(i * 7.2) + "cm]")
    tex.append(r"\node[font=\small\bfseries] at (1.85,2.40) {" + title + "};")
    for z in (0.8, 1.2, 1.6, 2.0, 2.2):
        tex.append(r"\draw[black!13] (0,%s) -- (3.7,%s);" % (z,z))
        tex.append(r"\node[left] at (0,%s) {%s};" % (z,z))
    tex += [r"\draw[black!60] (0,2.2) -- (0,.8) -- (3.7,.8);",
            r"\draw[black!65,dashed] (0,2.2) -- (3.7,2.2);",
            r"\draw[black!65,densely dotted] (1,.8) -- (1,2.2);",
            r"\node[anchor=north west] at (1.03,1.03) {switch};",
            r"\node at (1.85,.51) {Elapsed time (s)};"]
    for t in (0,1,2,3):
        tex.append(r"\node[below] at (%s,.8) {%s};" % (t,t))
    for p, ev, rows in traces:
        if ev.replace(" -> ", " to ") != title:
            continue
        style = "orange!85!black" if p == "AEN + RLS" else "violet!85!black,dashed"
        xy = ["(%.4f,%.4f)" % (float(row["t"]),float(row["evader_z"])) for row in rows]
        tex.append(r"\draw[line width=.7pt," + style + "] plot coordinates {" + " ".join(xy) + "};")
        tex.append(r"\fill[" + style.split(",")[0] + "] " + xy[-1] + " circle (1.35pt);")
    tex.append(r"\end{scope}")
tex += [r"\node[rotate=90] at (-.61,1.5) {Evader altitude (m)};",
        r"\draw[orange!85!black,thick] (1.15,.23)--(1.6,.23) node[right,black] {AEN + RLS};",
        r"\draw[violet!85!black,thick,dashed] (3.43,.23)--(3.88,.23) node[right,black] {AMSPBH};",
        r"\draw[black!65,dashed] (5.62,.23)--(6.07,.23) node[right,black] {Ceiling};",
        r"\end{tikzpicture}"]
(target / "figures/final/flight_altitude.tex").write_text("\n".join(tex)+"\n",encoding="utf-8")
