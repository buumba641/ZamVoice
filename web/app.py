import gradio as gr
from transformers import pipeline
import torch

# ---------------------------------------------------------------------------
# Model registry: language label -> Hugging Face repo id
# ---------------------------------------------------------------------------
MODELS = {
    "Tonga": "buumba641/tonga-whisper-medium-shona-proxy",
    "Bemba": "buumba641/bemba-whisper-medium-siwahili-final",
    "Nyanja": "buumba641/Nyanja-whisper-medium-shona-proxy",
}

DEVICE = 0 if torch.cuda.is_available() else -1

# Cache of loaded pipelines so we don't reload a model every request.
_pipeline_cache = {}


def get_pipeline(language: str):
    """Lazily load and cache the ASR pipeline for the selected language."""
    if language not in _pipeline_cache:
        repo_id = MODELS[language]
        _pipeline_cache[language] = pipeline(
            "automatic-speech-recognition",
            model=repo_id,
            device=DEVICE,
        )
    return _pipeline_cache[language]


def transcribe(audio_path: str, language: str):
    if audio_path is None:
        return "Please record or upload an audio clip first."
    if not language:
        return "Please select a language."

    try:
        asr = get_pipeline(language)
        result = asr(audio_path)
        return result["text"].strip()
    except Exception as e:
        return f"Error during transcription: {e}"


with gr.Blocks(title="ZamVoice — Zambian Language ASR Demo") as demo:
    gr.Markdown(
        """
        # 🎙️ ZamVoice — Zambian Language Speech Recognition
        Test automatic speech recognition for **Tonga**, **Bemba**, and **Nyanja**.
        Upload an audio file or record directly from your microphone, choose the
        matching language, and click **Transcribe**.
        """
    )

    with gr.Row():
        with gr.Column():
            language = gr.Dropdown(
                choices=list(MODELS.keys()),
                value="Bemba",
                label="Language",
            )
            audio = gr.Audio(
                sources=["upload", "microphone"],
                type="filepath",
                label="Audio input",
            )
            submit_btn = gr.Button("Transcribe", variant="primary")

        with gr.Column():
            output = gr.Textbox(label="Transcription", lines=8)

    submit_btn.click(fn=transcribe, inputs=[audio, language], outputs=output)

    gr.Markdown(
        """
        ---
        Models fine-tuned from Whisper-medium.
        First transcription for each language may take a little longer while the
        model loads.
        """
    )

if __name__ == "__main__":
    demo.launch()
