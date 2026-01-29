import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel

model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
    device_map="cuda:0",
    dtype=torch.bfloat16,
    attn_implementation="sdpa",
)

ref_audio = r"D:\DEEP LEARNING\qwen-tts-exp\voices\gabi-1.wav"
ref_text  = "Nigga. Get a Life. Get a Job. Love Yourself. The biggest obstacle to your success is procastination."

wavs, sr = model.generate_voice_clone(
    text="""Hey guys!!! i just broke up with my girlfriend.""",
    language="English",
    ref_audio=ref_audio,
    ref_text=ref_text,
)
sf.write("output_voice_clone_insta.wav", wavs[0], sr)