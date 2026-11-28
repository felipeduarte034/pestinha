"""Gera áudios TTS locais (Phonon/Gradium) para as frases dos personagens."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

RAIZ_PESTINHA = Path(__file__).resolve().parents[1]

PTTS_EXE = RAIZ_PESTINHA / "toolkit-fd" / "external-git" / "audio-model-tts" / "phonon-gradium" / ".venv" / "Scripts" / "ptts.exe"
MODEL_DIR = RAIZ_PESTINHA / "toolkit-fd" / "external-git" / "audio-model-tts" / "phonon-gradium" / "model-tts"

VOZ = "Vitor"
DURATION_DELTA = "-0.2"
CATEGORIAS = ("recadinhos", "recadinhos_tristes", "cartazes")


def carregar_frases(arquivo: Path) -> list[str]:
    """Lê frases não vazias e ignora comentários."""
    if not arquivo.exists():
        return []
    frases = []
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        texto = linha.strip()
        if texto and not texto.startswith("#"):
            frases.append(texto)
    return frases


def gerar_audio(texto: str, destino: Path, voz: str = VOZ) -> None:
    """Executa o ptts.exe para gerar um arquivo WAV."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(PTTS_EXE),
        "--model", str(MODEL_DIR),
        "--lang", "pt",
        "--quant", "q8",
        "--voice", voz,
        "-c", f"duration_delta={DURATION_DELTA}",
        texto,
        "-o", str(destino),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)


def gerar_para_pet(pet: str = "bryan", voz: str = VOZ) -> None:
    """Gera todos os áudios por categoria e salva o indice.json."""
    pasta_pet = RAIZ_PESTINHA / "pets" / pet
    pasta_audios = pasta_pet / "audios"
    pasta_audios.mkdir(parents=True, exist_ok=True)

    indice: dict[str, dict[str, str]] = {}
    total = 0

    for categoria in CATEGORIAS:
        frases = carregar_frases(pasta_pet / f"{categoria}.txt")
        indice[categoria] = {}
        for i, frase in enumerate(frases, start=1):
            if frase.startswith("[") and frase.endswith("]"):
                continue
            nome_arquivo = f"{i:03d}.wav"
            caminho_rel = f"{categoria}/{nome_arquivo}"
            destino = pasta_audios / categoria / nome_arquivo
            if not destino.exists():
                gerar_audio(frase, destino, voz=voz)
                print(f"[{pet}/{categoria}] {nome_arquivo}: {frase}")
            indice[categoria][frase] = caminho_rel
            total += 1

    (pasta_audios / "indice.json").write_text(
        json.dumps(indice, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Concluído ({pet}): {total} áudios indexados em {pasta_audios / 'indice.json'}")


if __name__ == "__main__":
    import sys
    pet_arg = sys.argv[1] if len(sys.argv) > 1 else "bryan"
    voz_arg = sys.argv[2] if len(sys.argv) > 2 else VOZ
    gerar_para_pet(pet_arg, voz_arg)
