# Use this in a script or REPL
from huggingface_hub import snapshot_download

repos = [
    "Qwen/Qwen3-TTS-Tokenizer-12Hz",
    "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",
    "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",
    "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
    "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
    "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
]

for repo in repos:
    local_dir = "./" + repo.split("/")[-1]
    snapshot_download(repo, local_dir=local_dir)
# repeat for other repos