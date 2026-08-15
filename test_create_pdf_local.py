from __future__ import annotations

import os
import sys
from pathlib import Path


def load_create_pdf_function():
    try:
        from app.pdf_generation import create_pdf_dorosli
    except ModuleNotFoundError as error:
        missing_module = error.name or "unknown"
        print(
            "Missing dependency: "
            f"{missing_module}. Install project dependencies with: pip install -r requirements.txt",
            file=sys.stderr,
        )
        raise SystemExit(1) from error

    return create_pdf_dorosli

def load_create_pdf_jednorazowa_function():
    try:
        from app.pdf_generation import create_pdf_dorosli_jednorazowa
    except ModuleNotFoundError as error:
        missing_module = error.name or "unknown"
        print(
            "Missing dependency: "
            f"{missing_module}. Install project dependencies with: pip install -r requirements.txt",
            file=sys.stderr,
        )
        raise SystemExit(1) from error

    return create_pdf_dorosli_jednorazowa

def load_lista_gosci_function():
    try:
        from app.pdf_generation import create_pdf_lista_gosci
    except ModuleNotFoundError as error:
        missing_module = error.name or "unknown"
        print(
            "Missing dependency: "
            f"{missing_module}. Install project dependencies with: pip install -r requirements.txt",
            file=sys.stderr,
        )
        raise SystemExit(1) from error

    return create_pdf_lista_gosci


def main() -> None:
    project_root = Path(__file__).resolve().parent
    output_dir = project_root / "tmp"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "sample_lista_dorosli.pdf"

    title = "Warsztaty testowe CAL"
    prowadzacy = "Anna Nowak"
    date = "2026-03-04"
    multiline_input = "\n".join(
        [
            "Jan Kowalski",
            "Maria Wisniewska",
            "Piotr Zielinski",
            "Katarzyna Lewandowska",
            "Michal Wojcik",
        ]
    )

    create_pdf_dorosli = load_create_pdf_function()
    create_pdf_dorosli_jdnorazowa = load_create_pdf_jednorazowa_function()
    create_pdf_lista_gosci = load_lista_gosci_function()

    previous_cwd = Path.cwd()
    try:
        os.chdir(project_root)
        create_pdf_dorosli(
            title=title,
            prowadzacy=prowadzacy,
            date=date,
            multiline_input=multiline_input,
            filename=str(output_file),
        )
        output_file = output_dir / "sample_lista_dorosli_jednorazowa.pdf"
        create_pdf_dorosli_jdnorazowa(
                    title=title,
                    prowadzacy=prowadzacy,
                    date=date,
                    multiline_input=multiline_input,
                    filename=str(output_file),
                )
        output_file = output_dir / "sample_lista_gosci.pdf"
        create_pdf_lista_gosci(
                            date="2026",
                            filename=str(output_file),
                            starting_number = str(25),
                        )
    finally:
        os.chdir(previous_cwd)

    print(f"PDF generated: {output_file}")




if __name__ == "__main__":
    main()
