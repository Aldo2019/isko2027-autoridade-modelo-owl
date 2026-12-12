import os
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

def parse_explanation_axioms(md_path):
    """Extract the plain Manchester-style axiom lines from a ROBOT explain .md file."""
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    header = ""
    axioms = []
    in_first_block = False
    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not in_first_block:
            header = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", s.strip("# ").strip())
            in_first_block = True
        elif in_first_block:
            if s.startswith("# "):
                break
            if s.startswith("- "):
                clean = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", s[2:].strip())
                axioms.append(clean)
    return header, axioms

def label_axiom(ax):
    if "InverseOf" in ax:
        return "(1)", 1
    if "max 1" in ax:
        return "(2)", 2
    if "Type LivroDeAutoriaUnica" in ax:
        return "(3)", 3
    if ax.startswith("robertWPrevost autorDe"):
        return "(4)", 4
    if "DifferentFrom" in ax:
        return "(5)", 5
    if ax.startswith("leaoXIV autorDe"):
        return "(6)", 6
    return "", 99

header_a, axioms_a = parse_explanation_axioms(os.path.join(OUT_DIR, "explicacao_A.md"))
header_b, axioms_b = parse_explanation_axioms(os.path.join(OUT_DIR, "explicacao_B_type.md"))

axioms_a_sorted = sorted([(label_axiom(a)[1], label_axiom(a)[0], a) for a in axioms_a])
axioms_b_sorted = sorted([(label_axiom(a)[1], label_axiom(a)[0], a) for a in axioms_b])

with open(os.path.join(OUT_DIR, "resultados_owlready2.txt"), "r", encoding="utf-8") as f:
    owl_txt = f.read()

assert "Resultado: INCONSISTENTE" in owl_txt
assert "Resultado: CONSISTENTE" in owl_txt
assert "leaoXIV sameAs robertWPrevost inferido? False" in owl_txt
assert "leaoXIV inferido idêntico a robertWPrevost? True" in owl_txt

# Figure dimensions: 15.5 cm x 12.0 cm at 300 dpi
CM_TO_IN = 1.0 / 2.54
fig_w_cm = 15.5
fig_h_cm = 12.0
fig = plt.figure(figsize=(fig_w_cm * CM_TO_IN, fig_h_cm * CM_TO_IN), dpi=300, facecolor="white")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 15.5)
ax.set_ylim(0, 12.0)
ax.axis("off")

# Colors
C_RED = "#8B1E1E"
C_RED_BG = "#FDF5F5"
C_RED_BORDER = "#C87A7A"
C_DARK = "#1E293B"
C_SLATE_BG = "#F6F8FA"
C_SLATE_BORDER = "#94A3B8"
C_CMD_BG = "#F1F5F9"
C_MUTED = "#475569"
C_ACCENT_BLUE = "#1E40AF"
C_BLUE_BG = "#F4F7FC"
C_BLUE_BORDER = "#7C9BC8"

def draw_box(x, y, w, h, fc, ec, lw=0.9, ls="-", r=0.14):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls
    )
    ax.add_patch(patch)

# =====================================================================
# PANEL (a): Com o axioma (5): erro detectado e explicado
# =====================================================================
draw_box(0.22, 6.28, 15.06, 5.50, fc="#FFFFFF", ec=C_RED_BORDER, lw=1.0, r=0.16)

# Header bar for panel (a)
draw_box(0.22, 11.12, 15.06, 0.66, fc=C_RED_BG, ec=C_RED_BORDER, lw=0.9, r=0.14)
ax.text(0.46, 11.45, "(a) Com o axioma (5): erro detectado e explicado",
        fontsize=9.3, fontweight="bold", family="DejaVu Serif", color=C_RED, va="center")
ax.text(15.04, 11.45, "ROBOT 1.9.11 · HermiT 1.4.5.456",
        fontsize=6.5, family="DejaVu Sans", color=C_MUTED, va="center", ha="right")

# Command + status strip
draw_box(0.44, 10.30, 14.62, 0.68, fc=C_CMD_BG, ec="#CBD5E1", lw=0.6, r=0.10)
ax.text(0.62, 10.79, "$ robot reason --reasoner hermit --input cenario_A.ttl",
        fontsize=6.7, family="DejaVu Sans Mono", color=C_DARK, va="center")
ax.text(0.62, 10.48, "ERROR: The ontology is inconsistent.  |  Owlready2 0.51: OwlReadyInconsistentOntologyError",
        fontsize=6.6, family="DejaVu Sans Mono", fontweight="bold", color=C_RED, va="center")

# Explanation sub-header
ax.text(0.46, 10.02, f"Justificativa única (robot explain --mode inconsistency):  {header_a}",
        fontsize=7.3, fontweight="bold", family="DejaVu Sans", color=C_DARK, va="center")

# Justification box with real verbatim ROBOT output
draw_box(0.44, 6.48, 14.62, 3.30, fc="#FFFFFF", ec="#D1D5DB", lw=0.7, ls="--", r=0.10)
y_cursor = 9.46
step_y = 0.52
for idx, lbl, txt in axioms_a_sorted:
    is_err = (idx == 6)
    is_ctrl = (idx == 5)
    txt_color = C_RED if is_err else (C_ACCENT_BLUE if is_ctrl else C_DARK)
    weight = "bold" if (is_err or is_ctrl) else "normal"
    if is_err:
        draw_box(0.54, y_cursor - 0.19, 14.42, 0.40, fc="#FEF2F2", ec="none", lw=0, r=0.06)
    elif is_ctrl:
        draw_box(0.54, y_cursor - 0.19, 14.42, 0.40, fc="#EFF6FF", ec="none", lw=0, r=0.06)
    ax.text(0.68, y_cursor, f"•  {txt}",
            fontsize=7.0, family="DejaVu Sans Mono", color=txt_color, fontweight=weight, va="center")
    if is_ctrl:
        tag = f"axioma {lbl} [decisão de controle]"
    elif is_err:
        tag = f"asserção {lbl} [conflitante]"
    else:
        tag = f"axioma {lbl}"
    ax.text(14.84, y_cursor, tag,
            fontsize=6.5, family="DejaVu Sans", color=txt_color if (is_err or is_ctrl) else C_MUTED,
            fontweight="bold" if (is_err or is_ctrl) else "normal", va="center", ha="right")
    y_cursor -= step_y

# =====================================================================
# PANEL (b): Sem o axioma (5): erro reproduzido sem alarme
# =====================================================================
draw_box(0.22, 0.22, 15.06, 5.80, fc="#FFFFFF", ec=C_SLATE_BORDER, lw=1.0, r=0.16)

# Header bar for panel (b)
draw_box(0.22, 5.36, 15.06, 0.66, fc=C_SLATE_BG, ec=C_SLATE_BORDER, lw=0.9, r=0.14)
ax.text(0.46, 5.69, "(b) Sem o axioma (5): erro reproduzido sem alarme",
        fontsize=9.3, fontweight="bold", family="DejaVu Serif", color=C_DARK, va="center")
ax.text(15.04, 5.69, "ROBOT 1.9.11 + Owlready2 0.51 · HermiT",
        fontsize=6.5, family="DejaVu Sans", color=C_MUTED, va="center", ha="right")

# Sub-box 1: Raciocínio padrão (silencioso)
draw_box(0.44, 4.44, 14.62, 0.78, fc=C_CMD_BG, ec="#CBD5E1", lw=0.6, r=0.10)
ax.text(0.62, 5.02, "1. Raciocínio padrão (robot reason --reasoner hermit / Owlready2 sync_reasoner_hermit):",
        fontsize=7.0, fontweight="bold", family="DejaVu Sans", color=C_DARK, va="center")
ax.text(0.62, 4.66, "Resultado: CONSISTENTE  |  leaoXIV.equivalent_to: []  |  sameAs exibido por padrão? False",
        fontsize=6.7, family="DejaVu Sans Mono", color=C_DARK, va="center")

# Sub-box 2: Consulta explícita {robertWPrevost}
draw_box(0.44, 3.44, 14.62, 0.86, fc=C_BLUE_BG, ec=C_BLUE_BORDER, lw=0.8, r=0.10)
ax.text(0.62, 4.08, "2. Consulta explícita aos membros da classe {robertWPrevost} (Owlready2 OneOf([rob])):",
        fontsize=7.0, fontweight="bold", family="DejaVu Sans", color=C_ACCENT_BLUE, va="center")
ax.text(0.62, 3.70, "Instâncias de {robertWPrevost}: [leaoXIV, robertWPrevost]  |  identidade inferida: True",
        fontsize=6.7, family="DejaVu Sans Mono", fontweight="bold", color=C_DARK, va="center")

# Explanation sub-header for panel (b)
ax.text(0.46, 3.16, f"Justificativa da fusão (robot explain --mode entailment):  {header_b}",
        fontsize=7.3, fontweight="bold", family="DejaVu Sans", color=C_DARK, va="center")

# Justification box with real verbatim ROBOT output for Scenario B
draw_box(0.44, 0.42, 14.62, 2.52, fc="#FFFFFF", ec="#D1D5DB", lw=0.7, ls="--", r=0.10)
y_cursor = 2.66
step_y = 0.46
for idx, lbl, txt in axioms_b_sorted:
    is_err = (idx == 6)
    txt_color = C_RED if is_err else C_DARK
    weight = "bold" if is_err else "normal"
    if is_err:
        draw_box(0.54, y_cursor - 0.17, 14.42, 0.36, fc="#FEF2F2", ec="none", lw=0, r=0.06)
    ax.text(0.68, y_cursor, f"•  {txt}",
            fontsize=7.0, family="DejaVu Sans Mono", color=txt_color, fontweight=weight, va="center")
    tag = f"asserção {lbl} [conflitante]" if is_err else f"axioma {lbl}"
    ax.text(14.84, y_cursor, tag,
            fontsize=6.5, family="DejaVu Sans", color=txt_color if is_err else C_MUTED,
            fontweight="bold" if is_err else "normal", va="center", ha="right")
    y_cursor -= step_y

out_png = os.path.join(OUT_DIR, "fig2.png")
fig.savefig(out_png, dpi=300, facecolor="white")
plt.close(fig)
print("Saved:", out_png)
