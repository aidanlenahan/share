"""Merge the chem review parts into two practice exams.

Reads  chem/parts/mixed_{1..6}.md and chem/parts/concept_{1,2}.md
Writes chem/Chem_Mixed_Review_Exam.md    (150 mixed-topic questions)
       chem/Chem_Concept_Review_Exam.md  (50 single-concept questions)

Each part numbers its questions 1..N and has its own `## Answer Key`; this renumbers
them consecutively and keeps every `## ` section heading.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "chem" / "parts"
QSTART = re.compile(r"^\*\*(\d+)\.\*\*(.*)$")
ANS = re.compile(r"^\*\*(\d+)\.(\s*[A-E]\.\*\*.*)$")

SETS = [
    ("Chem_Mixed_Review_Exam.md", "Chemistry Mixed Review: Lectures 7–17",
     "Mixed-topic questions in the style of Exam X-4. Most combine two or more ideas: light and spectra with the Bohr atom, matter waves with the particle in a box, orbitals with periodic trends, Lewis structures with VSEPR, hybridization with bond energies, and MO theory with the Lewis and valence-bond models. Constants: h = 6.626 × 10⁻³⁴ J·s, c = 3.00 × 10⁸ m/s, mₑ = 9.109 × 10⁻³¹ kg, R_E = 2.18 × 10⁻¹⁸ J, R_H = 1.097 × 10⁷ m⁻¹, N_A = 6.022 × 10²³ mol⁻¹, 1 eV = 1.602 × 10⁻¹⁹ J, hc = 1240 eV·nm.",
     [f"mixed_{i}.md" for i in range(1, 7)]),
    ("Chem_Concept_Review_Exam.md", "Chemistry Concept Review: Lectures 7–17",
     "Easier single-concept questions, a few from each lecture, in the same five-option format. Constants as in the Mixed Review.",
     ["concept_1.md", "concept_2.md"]),
]

def merge(dest, title, intro, files):
    body, key, offset = [], [], 0
    for f in files:
        lines = (PARTS / f).read_text(encoding="utf-8").splitlines()
        k = next(i for i, l in enumerate(lines) if re.match(r"^#+\s*Answer Key", l))
        nums, knums = [], []
        for l in lines[1:k]:
            m = QSTART.match(l)
            if m:
                nums.append(int(m.group(1))); body.append(f"**{int(m.group(1)) + offset}.**{m.group(2)}"); continue
            if l.strip() == "---":
                continue
            body.append(l)
        for l in lines[k + 1:]:
            m = ANS.match(l)
            if m:
                knums.append(int(m.group(1))); key.append(f"**{int(m.group(1)) + offset}.{m.group(2)}"); continue
            if l.strip() and l.strip() != "---":
                key.append(l)
        assert nums == list(range(1, len(nums) + 1)), (f, "questions not numbered 1..N")
        assert knums == nums, (f, "answer key does not match questions")
        print(f"  {f}: {len(nums)} -> {offset + 1}..{offset + len(nums)}")
        offset += len(nums)
    text = [f"# {title}", "", intro, ""] + body + ["", "---", "", "## Answer Key", ""] + [x for l in key for x in (l, "")]
    out = "\n".join(text)
    out = re.sub(r"\n{3,}", "\n\n", out).rstrip() + "\n"
    (ROOT / "chem" / dest).write_text(out, encoding="utf-8")
    print(f"{dest}: {offset} questions")

if __name__ == "__main__":
    for s in SETS:
        merge(*s)
