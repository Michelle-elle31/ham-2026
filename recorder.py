import datetime
import sounddevice as sd
import soundfile as sf

DEVICE = 2
FS = 48000

now = datetime.datetime.now()

filename = now.strftime(
    "recordings/%Y%m%d_%H%M%S.wav"
)

audio = sd.rec(
    int(10 * FS),
    samplerate=FS,
    channels=1,
    device=DEVICE
)

sd.wait()

sf.write(
    filename,
    audio,
    FS
)

print(filename)
