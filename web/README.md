# ZamVoice Web Demo

A free, browser-based demo for testing the ZamVoice ASR models — Tonga,
Bemba, and Nyanja — built with Gradio. This is the web counterpart to the
offline Flutter app in the rest of this repository; it uses the
full-precision Whisper checkpoints hosted on Hugging Face (as opposed to the
quantized GGML models used on-device).

## Models used

| Language | Hugging Face repo |
|---|---|
| Tonga  | `buumba641/tonga-whisper-medium-shona-proxy` |
| Bemba  | `buumba641/bemba-whisper-medium-siwahili-final` |
| Nyanja | `buumba641/Nyanja-whisper-medium-shona-proxy` |

## Files

- `app.py` — Gradio interface: language dropdown, mic/upload audio input, transcription output.
- `requirements.txt` — Python dependencies.

## Running locally

```bash
cd web_app
pip install -r requirements.txt
python app.py
```

## Deploying to Hugging Face Spaces

This folder is **not** the Space itself — Spaces are their own git repos on
Hugging Face, separate from GitHub. To deploy:

1. Create a new Space at huggingface.co/new-space, SDK = **Gradio**, free CPU.
2. Copy `app.py` and `requirements.txt` from this folder into the **root** of
   the Space repo (Spaces need `app.py` and `requirements.txt` at the top
   level, not inside a subfolder).
3. Add a `README.md` at the Space's root with this front matter at the top:

   ```yaml
   ---
   title: ZamVoice ASR Demo
   emoji: 🎙️
   colorFrom: green
   colorTo: blue
   sdk: gradio
   sdk_version: 4.44.0
   app_file: app.py
   pinned: false
   ---
   ```

4. Push/upload — the Space builds automatically and gives you a public URL.

(If you'd rather link the Space directly to this GitHub repo via its
"Link to a GitHub repository" setting instead of copying files manually, the
Space's sync currently expects `app.py` at repo root — so you'd point that
sync at a mirror/subtree of this folder, or keep a thin `app.py` at the repo
root that imports from `web_app/`.)
