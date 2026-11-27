"""AUDIO - reproduz áudios TTS pré-gerados junto com bilhetes e cartazes."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from ..paths import ROOT

_CACHE_INDICE: dict[Path, dict[str, dict[str, str]]] = {}
_AUDIO_ATIVO: bool = True


def definir_audio_ativo(ativo: bool) -> None:
    """Liga ou desliga a reprodução de áudio em tempo real."""
    global _AUDIO_ATIVO
    _AUDIO_ATIVO = bool(ativo)
    if not _AUDIO_ATIVO and sys.platform == "win32" and os.environ.get("QT_QPA_PLATFORM") != "offscreen":
        try:
            import winsound
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass


def _carregar_indice(pasta_audios: Path) -> dict[str, dict[str, str]]:
    """Carrega e faz cache do indice.json de uma pasta de áudios."""
    if pasta_audios not in _CACHE_INDICE:
        arquivo = pasta_audios / "indice.json"
        if arquivo.exists():
            try:
                _CACHE_INDICE[pasta_audios] = json.loads(arquivo.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                _CACHE_INDICE[pasta_audios] = {}
        else:
            _CACHE_INDICE[pasta_audios] = {}
    return _CACHE_INDICE[pasta_audios]


def tocar_frase(pasta_audios: Path | None, categoria: str, texto: str) -> bool:
    """Toca o áudio WAV correspondente à frase de forma assíncrona (Windows)."""
    if not _AUDIO_ATIVO or not texto or sys.platform != "win32" or os.environ.get("QT_QPA_PLATFORM") == "offscreen":
        return False

    base = pasta_audios if pasta_audios is not None else (ROOT / "pets" / "bryan" / "audios")
    indice = _carregar_indice(base)
    relativo = indice.get(categoria, {}).get(texto.strip())
    if not relativo:
        return False

    caminho = base / relativo
    if not caminho.exists():
        return False

    try:
        import winsound
        winsound.PlaySound(str(caminho), winsound.SND_FILENAME | winsound.SND_ASYNC)
        return True
    except RuntimeError:
        return False
