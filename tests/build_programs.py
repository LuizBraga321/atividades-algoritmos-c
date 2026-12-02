"""Build each exercise separately and link the two sources of Visão do Banco."""

import os
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
BANK_SOURCES = (Path("Visao_do_Banco/main.c"), Path("Visao_do_Banco/banco.c"))


def build_programs(destination):
    compiler = os.environ.get("CC", "gcc")
    targets = {}
    for source in sorted(ROOT.rglob("*.c")):
        path = source.relative_to(ROOT)
        if path not in BANK_SOURCES:
            targets[path.with_suffix("").as_posix()] = ("c17", [path])
    targets["Visao_do_Banco/banco"] = ("c99", BANK_SOURCES)

    programs = {}
    for name, (standard, sources) in targets.items():
        output = destination / (name + (".exe" if os.name == "nt" else ""))
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [compiler, f"-std={standard}", "-Wall", "-Wextra", "-Wpedantic",
             "-Werror", *map(str, sources), "-lm", "-o", str(output)],
            cwd=ROOT, check=True, timeout=60,
        )
        programs[name] = output
    print(f"{compiler}: {len(programs)} programas compilados.", flush=True)
    return programs
