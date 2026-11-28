"""ESCUTA - reconhecimento de voz offline (Vosk) com palavra-chave 'pestinha'."""

from __future__ import annotations

import json
import os
import queue
import threading
import time
from pathlib import Path

from PySide6.QtCore import QObject, Signal

from ..log import log
from ..paths import ROOT

MODELO_VOSK = ROOT / "toolkit-fd" / "external-git" / "audio-model-stt" / "vosk-model-small-pt-0.3"
WAKE_WORD = "oi amigo"
JANELA_ATIVA_S = 5.0

COMANDOS = (
    "jogar bolinha",
    "guardar bolinha",
    "dormir",
    "trabalhar",
    "esconder notebook",
    "mostrar notebook",
    "aprontar",
    "travessura",
    "limpar",
    "castigo",
    "pausar",
    "voltar",
    "esconder",
    "mudo",
    "falar",
)

GRAMATICA = json.dumps([WAKE_WORD, *COMANDOS, "[unk]"], ensure_ascii=False)


class EscutaVoz(QObject):
    """Ouve o microfone em thread separada e emite sinais ao reconhecer 'pestinha' + comando."""

    acordou = Signal()
    comando_ouvido = Signal(str)

    def __init__(self, modelo_dir: Path | None = None):
        """Inicializa o estado da escuta sem abrir o microfone até ser ativada."""
        super().__init__()
        self.modelo_dir = modelo_dir or MODELO_VOSK
        self._ativo = False
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None
        self._ativo_ate = 0.0

    def definir_ativo(self, ativo: bool) -> None:
        """Liga ou desliga a escuta em tempo real."""
        ativo = bool(ativo)
        if ativo == self._ativo:
            return
        self._ativo = ativo
        if ativo:
            self._iniciar()
        else:
            self._parar()

    def _iniciar(self) -> None:
        """Inicia a thread de captura de áudio (ignorada em modo offscreen/testes)."""
        if os.environ.get("QT_QPA_PLATFORM") == "offscreen":
            return
        if not self.modelo_dir.exists():
            log(f"[escuta] modelo Vosk não encontrado em {self.modelo_dir}")
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._loop, name="pestinha-escuta", daemon=True)
        self._thread.start()

    def _parar(self) -> None:
        """Sinaliza a parada da thread de captura."""
        self._stop_event.set()
        self._thread = None

    def _processar_texto(self, texto: str) -> None:
        """Verifica wake word e comandos no texto reconhecido."""
        texto = texto.strip().lower()
        if not texto or texto == "[unk]":
            return

        agora = time.monotonic()
        if WAKE_WORD in texto:
            self._ativo_ate = agora + JANELA_ATIVA_S
            self.acordou.emit()
            log("[escuta] acordou com 'pestinha'")
            resto = texto.replace(WAKE_WORD, "").strip()
            if resto:
                self._disparar_se_comando(resto)
            return

        if agora <= self._ativo_ate:
            self._disparar_se_comando(texto)

    def _disparar_se_comando(self, texto: str) -> None:
        """Emite o comando se corresponder a um dos comandos mapeados."""
        for cmd in COMANDOS:
            if cmd in texto:
                self._ativo_ate = 0.0
                log(f"[escuta] comando reconhecido: {cmd}")
                self.comando_ouvido.emit(cmd)
                return

    def _loop(self) -> None:
        """Captura áudio do microfone e envia para o Vosk."""
        try:
            import sounddevice as sd
            from vosk import KaldiRecognizer, Model, SetLogLevel
        except ImportError as err:
            log(f"[escuta] dependência ausente: {err}")
            return

        SetLogLevel(-1)
        try:
            modelo = Model(str(self.modelo_dir))
            rec = KaldiRecognizer(modelo, 16000, GRAMATICA)
        except Exception as err:
            log(f"[escuta] erro ao carregar modelo Vosk: {err}")
            return

        fila: queue.Queue[bytes] = queue.Queue()

        def callback(indata, _frames, _time_info, _status):
            if not self._stop_event.is_set():
                fila.put(bytes(indata))

        log(f"[escuta] microfone ativo (aguardando '{WAKE_WORD}')")
        try:
            with sd.RawInputStream(
                samplerate=16000,
                blocksize=4000,
                dtype="int16",
                channels=1,
                callback=callback,
            ):
                while not self._stop_event.is_set():
                    try:
                        bloco = fila.get(timeout=0.2)
                    except queue.Empty:
                        continue
                    if rec.AcceptWaveform(bloco):
                        resultado = json.loads(rec.Result())
                        texto = resultado.get("text", "")
                        if texto and texto != "[unk]":
                            log(f"[escuta] ouviu: {texto}")
                        self._processar_texto(texto)
                    else:
                        parcial = json.loads(rec.PartialResult()).get("partial", "")
                        if WAKE_WORD in parcial and time.monotonic() > self._ativo_ate:
                            self._ativo_ate = time.monotonic() + JANELA_ATIVA_S
                            self.acordou.emit()
                            log(f"[escuta] acordou com '{WAKE_WORD}' (parcial)")
        except Exception as err:
            log(f"[escuta] erro no microfone: {err}")
        finally:
            log("[escuta] microfone desligado")
