"""Genera la sección de exámenes (5 preguntas gratuitas, ES/EN) dentro de dist/.
build.js lo ejecuta al final. El examen completo (216 preguntas) está en medpedia.net.
Uso: python3 tools/examenes/examenes.py   (desde la raíz del repo, con dist/ ya generado)"""
import os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(D, "build.py"), os.path.join(D, "config.json")], check=True)
for f, new in [("dist/examenes/index.html", "› Exámenes"), ("dist/examenes/banco/index.html", '› <a href="../">Exámenes</a> › Banco de preguntas'),
               ("dist/en/exams/index.html", "› Exams"), ("dist/en/exams/question-bank/index.html", '› <a href="../">Exams</a> › Question bank')]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'(<nav class="crumbs wrap" aria-label="breadcrumb">.*?</a>) › Quiz</nav>', lambda m: m.group(1) + " " + new + "</nav>", s, count=1)
    s = s.replace(' class="on" aria-current="page">Quiz', ">Quiz")
    open(f, "w", encoding="utf-8").write(s)
