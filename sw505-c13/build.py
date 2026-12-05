import subprocess
import sys
from pathlib import Path


def run_step(name: str, cmd: list[str]) -> None:
    print(f"\n=== Etapa: {name} ===")
    result = subprocess.run(cmd, check=False)
    if result.returncode != 0:
        print(f"[ERROR] La etapa '{name}' falló con código {result.returncode}.")
        sys.exit(result.returncode)


def main() -> None:
    python_exe = sys.executable
    docs_dir = Path("docs")
    docs_dir.mkdir(exist_ok=True)

    run_step("1. Verificar dependencias", [python_exe, "-m", "pytest", "--version"])
    run_step("2. Ejecutar pruebas", [python_exe, "-m", "pytest", "-v"])
    run_step("3. Análisis estático", [python_exe, "-m", "ruff", "check", "src", "tests"])
    run_step(
        "4. Generar documentación",
        [python_exe, "-m", "pydoc", "-w", "src.calculadora"],
    )

    generated_html = Path("src.calculadora.html")
    if generated_html.exists():
        target = docs_dir / "calculadora.html"
        generated_html.replace(target)
        print(f"Documentación guardada en {target}")


if __name__ == "__main__":
    main()
