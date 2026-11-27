# Phonon TTS (Gradium) — PT-BR Local

Configuração local do modelo **Gradium Phonon (`phonon-40m-pt`)** para geração de voz em português (24 kHz) rodando 100% em CPU via `ptts`.

> ⚠️ **Atenção à Licença (`CC BY-NC 4.0`):** O modelo `gradium/phonon-40m-pt` é licenciado apenas para **uso não comercial** (testes, protótipos e estudos). Para produção comercial, é necessário licença comercial junto à Gradium ou utilizar outro provedor/modelo com licença permissiva.

---

## 1. Setup do Ambiente (Python)

A partir desta pasta (`phonon-gradium/`):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install ptts
```

---

## 2. Download do Modelo (Hugging Face)

Os pesos do modelo são ignorados pelo `.gitignore`. Para baixar:

1. Acesse [gradium/phonon-40m-pt](https://huggingface.co/gradium/phonon-40m-pt), faça login no Hugging Face e aceite os termos de acesso.
2. Na aba **Files and versions**, baixe estes **4 arquivos** e coloque-os em `model-tts/`:
   - `config.json`
   - `default-voice.safetensors`
   - `model.q8.gguf`
   - `tokenizer.json`

---

## 3. Como Gerar Áudio

```powershell
.\.venv\Scripts\ptts.exe --model .\model-tts --lang pt --quant q8 --voice Marcelo -c duration_delta=-0.2 "Seu texto aqui." -o saida.wav
```

### Parâmetros úteis
- `--voice <Nome>`: escolhe a voz do catálogo (baixado automaticamente no cache local).
- `-c duration_delta=-0.2`: ajusta a velocidade da fala (valores negativos aceleram; positivos desaceleram; `0.0` é o padrão).
- `-t <valor>`: controla a temperatura/variação da entonação (padrão `0.8`).
- `-s <numero>`: fixa a seed para repetir exatamente a mesma entonação.

---

## 4. Vozes Disponíveis em Português (12)

- **Femininas:** `Manuela-Lu`, `Isadora`, `Débora`, `Rafaela`, `Clarice`, `Flávia`
- **Masculinas:** `Davi`, `Igor`, `Kauã`, `Vitor`, `Otávio`, `Marcelo`

Para listar todas as vozes do catálogo:
```powershell
.\.venv\Scripts\ptts.exe --list-voices
```
