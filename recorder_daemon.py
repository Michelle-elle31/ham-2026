import datetime
import pathlib
import sounddevice as sd
import soundfile as sf

DEVICE = 2
FS = 48000
SEC = 10

pathlib.Path("recordings").mkdir(
    exist_ok=True
)

while True:

    ts = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"recordings/{ts}.wav"
    )

    print("REC", filename)

    audio = sd.rec(
        int(FS*SEC),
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
