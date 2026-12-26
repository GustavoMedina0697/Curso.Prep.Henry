"""Genera el plugin de skills para el chat a partir de .claude/agents.

Uso: python3 dealer/generar_plugin.py <carpeta-de-salida>
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VERSION = "0.3.0"
PRIVACIDAD = (
    "5. **Privacidad.** Pide solo los datos necesarios. No pidas ni repitas SSN, números de licencia, "
    "cuentas bancarias o solicitudes de crédito completas; sugiere taparlos antes de subir un documento. "
    "Nunca pongas precios mínimos, márgenes ni datos de clientes en textos para publicar."
)


def main(salida):
    salida.mkdir(parents=True, exist_ok=True)
    reglas = (RAIZ / "dealer/reglas.md").read_text()
    reglas = re.sub(r"^5\. .*$", lambda _: PRIVACIDAD, reglas, flags=re.M)
    reglas = reglas.replace("dealer/referencia-legal-fiscal.md", "referencia-legal-fiscal.md")
    reglas = reglas.replace("todos los agentes", "todos los skills").replace("qué agente", "qué skill")
    referencia = (RAIZ / "dealer/referencia-legal-fiscal.md").read_text()

    for agente in sorted((RAIZ / ".claude/agents").glob("*.md")):
        _, cabecera, cuerpo = agente.read_text().split("---\n", 2)
        cabecera = re.sub(r"^tools:.*\n", "", cabecera, flags=re.M)
        cuerpo = cuerpo.replace("`dealer/reglas.md`", "`references/reglas.md`")
        cuerpo = cuerpo.replace("`dealer/referencia-legal-fiscal.md`", "`references/referencia-legal-fiscal.md`")
        cuerpo = cuerpo.replace("No guardes SSN, documentos de identidad, datos médicos ni expedientes en este repositorio.", "No pidas SSN, documentos de identidad ni datos médicos en el chat.")
        cuerpo = cuerpo.replace("No los guardes en este repositorio.", "No pidas que los peguen en el chat.")
        cuerpo = cuerpo.replace("otro agente", "otro skill").replace("los agentes legales", "los skills legales")
        refs = salida / "skills" / agente.stem / "references"
        refs.mkdir(parents=True, exist_ok=True)
        (refs.parent / "SKILL.md").write_text(f"---\n{cabecera}---\n{cuerpo}")
        (refs / "reglas.md").write_text(reglas)
        (refs / "referencia-legal-fiscal.md").write_text(referencia)

    manifiesto = salida / ".claude-plugin/plugin.json"
    manifiesto.parent.mkdir(exist_ok=True)
    manifiesto.write_text(json.dumps({
        "name": "equipo-dealer",
        "version": VERSION,
        "description": "Equipo de 13 especialistas para un dealer de usados en Georgia: gerencia, compras, "
                       "taller, diagnóstico mecánico, ventas, marketing, F&I, títulos, recursos humanos, legal y finanzas.",
    }, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
