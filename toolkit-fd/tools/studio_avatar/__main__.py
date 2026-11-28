"""Ponto de entrada do Studio de Avatar (preview em tempo real com hot-reload)."""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
TOOLS_DIR = Path(__file__).resolve().parents[1]
for p in (str(RAIZ), str(TOOLS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from PySide6.QtWidgets import QApplication  # noqa: E402
from studio_avatar.janela import StudioJanela  # noqa: E402


def main():
    """Abre a janela do Studio de Avatar."""
    app = QApplication(sys.argv)
    janela = StudioJanela()
    janela.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
