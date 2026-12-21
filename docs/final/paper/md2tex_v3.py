"""Build paper.tex from paper_v3_clean.md (IEEEtran conference). Usage: python3 -I md2tex_v3.py clean.md out.tex"""
import re
import sys

src = open(sys.argv[1]).read()
body = re.sub(r"^---.*?---\n", "", src, flags=re.S)
body = body.split("## References")[0]

CITES = [  # (literal text, replacement with cite), first occurrence only
    ("(MRO) in TS 36.300.", "(MRO) in TS 36.300~\\cite{ts36300}."),
    ("TR 36.839 defines handover failure", "TR 36.839~\\cite{tr36839} defines handover failure"),
    ("Dir-GNN aggregates", "Dir-GNN~\\cite{rossi} aggregates"),
    ("Our layer uses GINEConv,", "Our layer uses GINEConv~\\cite{hu},"),
    ("also suggested SEAL and", "also suggested SEAL~\\cite{zhang} and"),
    ("GQN tunes", "GQN~\\cite{bouton} tunes"),
    ("TR 36.814 and TR 36.872", "TR 36.814~\\cite{tr36814} and TR 36.872~\\cite{tr36872}"),
    ("from R2-122522,", "from R2-122522~\\cite{r2122522},"),
    ("TR 38.901 UMi path loss", "TR 38.901~\\cite{tr38901} UMi path loss"),
    ("outside the TS 36.331 p-a list (", "outside the TS 36.331~\\cite{ts36331} p-a list ("),
]
MATH = [
    ("g(h_i, h_j, e_ij)", r"$g(\mathbf{h}_i,\mathbf{h}_j,\mathbf{e}_{ij})$"),
    ("(h_i, h_j, e_ij)", r"$(\mathbf{h}_i,\mathbf{h}_j,\mathbf{e}_{ij})$"),
    ("L - E - lambda P", r"$L-E-\lambda P$"), ("lambda weights", r"$\lambda$ weights"),
    ("L + E + lambda P", r"$L+E+\lambda P$"),
    ("CIO_ij different from CIO_ji", r"$\mathrm{CIO}_{ij}\neq\mathrm{CIO}_{ji}$"),
    ("(i, j)", r"$(i,j)$"), ("(j, i)", r"$(j,i)$"), ("cell i sees towards cell j", r"cell $i$ sees towards cell $j$"),
    ("Hys_eff", r"Hys$_{\mathrm{eff}}$"), ("P_A", r"$P_{\mathrm{A}}$"),
    ("p < 0.05", r"$p<0.05$"), ("N310 = N311 = 1", r"N310\,=\,N311\,=\,1"), ("k = 4", r"$k=4$"),
]


def inline(t):
    for a, b in CITES:
        if a in t:
            t = t.replace(a, b, 1)
    keep = {}

    def stash(m):
        keep[f"@@{len(keep)}@@"] = m
        return f"@@{len(keep) - 1}@@"
    for a, b in MATH:
        while a in t:
            t = t.replace(a, stash(b), 1)
    t = re.sub(r"\\cite\{[^}]*\}", lambda m: stash(m.group(0)), t)
    t = re.sub(r"(\d(?:\.\d+)?)e-(\d+)", lambda m: stash(rf"${m.group(1)}\times10^{{-{m.group(2)}}}$"), t)
    t = re.sub(r"(\d)x\b", lambda m: stash(m.group(1) + r"$\times$"), t)
    t = t.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")
    t = re.sub(r'"([^"]+)"', r"``\1''", t)
    t = re.sub(r"(?<![\w.\-])-(?=\d)", r"\\textminus{}", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", t)
    t = re.sub(r"\*(.+?)\*", r"\\textit{\1}", t)
    t = re.sub(r"(\d) (dB|ms|s|m|km/h|\\%)(?![\w])", r"\1~\2", t)
    t = t.replace("draft's", "draft\u2019s").replace("loop's", "loop\u2019s").replace("network's", "network\u2019s")
    t = t.replace("rule's", "rule\u2019s").replace("neighbours'", "neighbours\u2019")
    for k, v in keep.items():
        t = t.replace(k, v)
    for k, v in keep.items():
        t = t.replace(k, v)
    return t.replace("\u2019", "'")


FIGS = {"fig_mechanism.png": ("fig_mechanism.pdf", "fig:mech"),
        "fig_results.png": ("fig_results.pdf", "fig:res"),
        "fig_direction_map_col.png": ("fig_direction_map_col.pdf", "fig:map")}
COLSPEC = {"Item": r"@{}p{0.25\columnwidth}X@{}", "Comparison on PC (problems per run)": r"@{}X l@{}",
           "Test": r"@{}X l@{}", "Scenario": r"@{}p{0.33\columnwidth}p{0.085\columnwidth}X@{}",
           "Check": r"@{}p{0.36\columnwidth}X@{}"}
out, lines, i = [], body.split("\n"), 0
abstract = False
while i < len(lines):
    ln = lines[i]
    if ln.startswith("## Abstract"):
        out.append(r"\begin{abstract}")
        abstract = True
    elif ln.startswith("## "):
        if abstract:
            out.append(r"\end{abstract}")
            out.append(r"\begin{IEEEkeywords}mobility robustness optimisation, handover, cell individual offset, "
                       r"directed graph neural network, 3GPP\end{IEEEkeywords}")
            abstract = False
        name = ln[3:].strip()
        out.append(r"\section*{Reproducibility}" if name == "Reproducibility" else rf"\section{{{name}}}")
    elif ln.startswith("### "):
        out.append(rf"\subsection{{{ln[4:].strip()}}}")
    elif ln.startswith("!["):
        fn = re.search(r"\((.+?)\)", ln).group(1)
        cap = lines[i + 2]
        cap = re.sub(r"^Fig\. \d\. ", "", cap)
        path, lab = FIGS[fn]
        out.append(rf"%FIG {lab}" + "\n" + r"\begin{figure}[t]\centering" + "\n"
                   + rf"\includegraphics[width=0.85\columnwidth]{{{path}}}" + "\n"
                   + rf"\caption{{{inline(cap)}}}\label{{{lab}}}" + "\n" + r"\end{figure}")
        i += 3
        continue
    elif ln.startswith("|"):
        tab = []
        while i < len(lines) and lines[i].startswith("|"):
            tab.append(lines[i])
            i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        cap = re.sub(r"^Table [IVX]+\. ", "", lines[i])
        i += 1
        cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tab]
        head, rows = cells[0], cells[2:]
        n = len(head)
        spec = COLSPEC[head[0]]
        t = [r"\begin{table}[t]\centering\footnotesize", rf"\caption{{{inline(cap)}}}",
             r"\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.08}",
             rf"\begin{{tabularx}}{{\columnwidth}}{{{spec}}}", r"\toprule",
             " & ".join(r"\textbf{" + inline(h) + "}" for h in head) + r" \\", r"\midrule"]
        for r in rows:
            if all(not c for c in r[1:]) and r[0].startswith("*"):
                t.append(rf"\multicolumn{{{n}}}{{@{{}}l}}{{{inline(r[0])}}} \\")
            else:
                t.append(" & ".join(inline(c) for c in r) + r" \\")
        t += [r"\bottomrule", r"\end{tabularx}", r"\end{table}"]
        out.append("%TAB\n" + "\n".join(t))
        continue
    elif ln.startswith("- "):  # findings list: "- " in the md, numbered in the PDF
        items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(r"\item " + inline(lines[i][2:]))
            i += 1
        out.append(r"\begin{enumerate}\setlength{\itemsep}{0pt}" + "\n" + "\n".join(items) + "\n" + r"\end{enumerate}")
        continue
    elif ln.strip():
        out.append(inline(ln))
    else:
        out.append("")
    i += 1

pre = r"""\documentclass[conference]{IEEEtran}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{microtype}
\usepackage{amsmath,amssymb}
\usepackage{booktabs,tabularx}
\usepackage{graphicx}
\usepackage{url}
\usepackage{cite}
\usepackage{textcomp}
\hyphenation{Dir-GNN GINE-Conv}
\begin{document}
\title{When Do Handover Offsets Need Direction?\\ A Dir-GNN Study}
\author{\IEEEauthorblockN{Efe Olgun}\thanks{EE492 graduation project. Research direction by Prof. Alexis Aravanis; thesis supervisor Prof. Mutlu Koca.}}
\maketitle
"""
post = r"""
\begin{thebibliography}{99}
\bibitem{tr36839} 3GPP, ``Mobility enhancements in heterogeneous networks,'' 3GPP TR 36.839, V11.1.0, Dec. 2012.
\bibitem{tr38901} 3GPP, ``Channel model for frequencies from 0.5 to 100 GHz (UMi),'' 3GPP TR 38.901, V19.5.0, Sep. 2026.
\bibitem{ts36300} 3GPP, ``E-UTRA and E-UTRAN overall description (MRO, clause 22.4.2),'' 3GPP TS 36.300, V19.2.0.
\bibitem{ts36331} 3GPP, ``RRC (Q-OffsetRange, p-a, Hysteresis),'' 3GPP TS 36.331, V19.4.0.
\bibitem{tr36814} 3GPP TR 36.814, V9.2.0 (clustered user placement).
\bibitem{tr36872} 3GPP TR 36.872, V12.1.0 (clustered user placement).
\bibitem{r2122522} Ericsson, ST-Ericsson, ``Investigating pico deployments under high system load,'' 3GPP RAN2 \#78, R2-122522, May 2012.
\bibitem{rossi} E. Rossi, B. Charpentier, F. Di Giovanni, F. Frasca, S. G{\"u}nnemann, and M. M. Bronstein, ``Edge directionality improves learning on heterophilic graphs,'' LoG, PMLR vol. 231, 2024.
\bibitem{hu} W. Hu \emph{et al.}, ``Strategies for pre-training graph neural networks,'' ICLR 2020 (GINEConv).
\bibitem{zhang} M. Zhang and Y. Chen, ``Link prediction based on graph neural networks'' (SEAL), NeurIPS 2018.
\bibitem{bouton} M. Bouton \emph{et al.}, ``Multi-agent RL with graph Q-networks for antenna tuning,'' arXiv:2302.01199.
\end{thebibliography}
\end{document}
"""
tex = "\n".join(out)
tex = re.sub(r"(\\textbf\{Reproducibility\.\}[^\n]*)", lambda m: "{\\raggedright " + m.group(1) + "\\par}", tex)
tex = tex.replace("efeolgun/ee492-dirgnn-mro", r"\path{efeolgun/ee492-dirgnn-mro}")
tex = tex.replace(r"\path{efeolgun/ee492-dirgnn\textminus{}mro}", r"\path{efeolgun/ee492-dirgnn-mro}")
tex = re.sub(r"Fig\. (\d)", lambda m: "Fig.~\\ref{" + ["fig:mech", "fig:res", "fig:map"][int(m.group(1)) - 1] + "}", tex)
tex = re.sub(r"\(Fig\.~\\ref\{fig:mech\}([ab])\)", r"(Fig.~\\ref{fig:mech}\1)", tex)
tex = re.sub(r"Table (I{1,3}|IV|V)\b", lambda m: "Table~\\ref{tab:" + m.group(1) + "}", tex)
k = iter(["I", "II", "III", "IV", "V"])
tex = re.sub(r"(\\caption\{[^\n]*\})(\n\\setlength)", lambda m: m.group(1) + "\\label{tab:" + next(k) + "}" + m.group(2), tex)
tex = tex.replace("\\subsection{In-standard P_A forms}", "\\subsection{In-standard $P_A$ forms}")
open(sys.argv[2], "w").write(pre + tex + post)
