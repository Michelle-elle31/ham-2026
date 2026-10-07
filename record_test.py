import sounddevice as sd
import soundfile as sf

DEVICE = 2
FS = 48000

print("録音開始")

audio = sd.rec(
    int(5 * FS),
    samplerate=FS,
    channels=1,
    device=DEVICE
)

sd.wait()

print("保存中")

sf.write(
    "ic705_test.wav",
    audio,
    FS
)

print("完了")
