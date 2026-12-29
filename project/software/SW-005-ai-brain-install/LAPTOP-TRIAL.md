# Laptop trial: run Rocky's AI without the robot

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>. Based on his [brain guide 01](../../../docs/guides/brain/01-brain-on-pc.md).*

You will talk to Rocky through the laptop's webcam, microphone and speakers.
Nothing needs to be bought, and nothing moves. The results decide whether a
12 GB always-on PC is big enough (HW-019).

**Status:** the package versions below fit together on paper for Windows and
Python 3.13. Nobody has run them on an RTX 5080 yet. Write down every problem,
because that is the point of the trial.

You need Windows 11, about 40 GB of free disk space, and the laptop plugged in.
Run the commands in **PowerShell**, one block at a time.

## 1. Install the basics

- A current [NVIDIA driver](https://www.nvidia.com/drivers)
- [Git](https://git-scm.com/download/win)
- [Python 3.13, 64-bit](https://www.python.org/downloads/windows/), not a newer version
- [Ollama](https://ollama.com/download)

Check them:

```powershell
nvidia-smi
git --version
py -3.13 --version
ollama --version
```

## 2. Get the code and its packages

```powershell
cd $HOME
git clone https://github.com/1nvdrZim/rocky-hexapod-zim.git
cd rocky-hexapod-zim\brain
py -3.13 -m venv .venv-tts
.venv-tts\Scripts\python -m pip install --upgrade pip
.venv-tts\Scripts\pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cu128
```

This differs from the original guide: its PyTorch 2.6.0 doesn't support RTX 50 cards.

Install the rest without the two old PyTorch lines. This also replaces `av`
19.0.0, an audio and video package its makers withdrew because of a memory bug:

```powershell
(Get-Content requirements.txt) -notmatch '^torch' -replace '^av==.*', 'av==19.0.2' | Set-Content $env:TEMP\rocky-req.txt -Encoding ascii
.venv-tts\Scripts\pip install -r $env:TEMP\rocky-req.txt
```

Check that PyTorch can use the card. It should print `2.8.0+cu128`, the card's name and a number, with no warning:

```powershell
.venv-tts\Scripts\python -c "import torch; x=torch.ones(1000,1000,device='cuda'); print(torch.__version__, torch.cuda.get_device_name(0), (x@x).sum().item())"
```

## 3. Get the language model

```powershell
ollama pull gemma4:12b
$from = @((ollama show --modelfile gemma4:12b | Select-String '^FROM ').Line)
$from
```

There should be two `FROM` lines: the model and its image reader. Compare the
long codes with those in `Modelfile.gemma4-nodraft`. If they differ, Ollama has
updated the model: note it and carry on. If there aren't exactly two lines, stop and ask.

```powershell
$rest = (Get-Content Modelfile.gemma4-nodraft) -notmatch '^FROM '
$from + $rest | Set-Content $env:TEMP\Modelfile.rocky -Encoding ascii
ollama create gemma4-12b-nodraft -f $env:TEMP\Modelfile.rocky
```

## 4. Get the fast model server

1. Open the [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases).
2. Download the Windows x64 **CUDA 13** zip, and the matching `cudart` zip.
3. Unzip both into `rocky-hexapod-zim\tools\llama.cpp\`, so that `llama-server.exe` is directly inside that folder.

## 5. Check, then talk

Close games and video editors. From the `brain` folder, start with the check:

```powershell
$rocky = '--body','--model','gemma4-12b-nodraft','--whisper-compute','int8_float16','--mode','en'
.venv-tts\Scripts\python rocky_voice.py @rocky --check
```

Fix every `KO`. A camera or microphone `KO` often means a Windows privacy
setting is blocking desktop apps. A `!!` about a dry-run body is expected.

```powershell
.venv-tts\Scripts\python rocky_voice.py @rocky
```

The first start downloads the voice and speech models, so it takes longer. The
voice model's license allows noncommercial use only. Say "Rocky", then talk.
Press Ctrl+C to stop.

If speech recognition stops with a `cuBLAS` or `int8` error, change
`int8_float16` to `float16` in the `$rocky` line. That uses about 0.4 GB more
graphics memory, so note it.

## 6. Measure

Before starting Rocky, open a second PowerShell window and leave this running:

```powershell
nvidia-smi --query-gpu=timestamp,memory.used,power.draw,temperature.gpu --format=csv -l 5 | Tee-Object $HOME\rocky-gpu.csv
```

Record about ten seconds without Rocky, then use him for 30 minutes.

| Test | Pass | Result |
| --- | --- | --- |
| Say "Rocky" from 2 m, 10 times | 9 answers | |
| Hold up 5 objects and ask what they are | 4 correct | |
| Ask for the side of an object, left or right, 10 times | 9 correct | |
| Time from your last word to his first sound, 5 times | Under 2 s | |
| Tell him a fact, restart him, ask for it | He remembers | |
| Graphics memory before Rocky, and the highest with him | See below | |
| Browser and normal programs open at the same time | Still usable | |
| 30 minutes of use | No crash | |

**Is 12 GB enough?** Take the highest memory number and subtract the number from
before Rocky. A 12 GB card is comfortable below about 10,500 MiB. Above
11,000 MiB, don't buy one before we reduce the memory he uses.

Send back the table, any error text and which steps differed. Leave out names,
photos and addresses, because this repo is public.

## 7. Teach him now, move it later

What he learns stays in `brain\memory\`, which git ignores. It moves to the
always-on PC by copying that folder. See [SW-006](../SW-006-move-the-brain-to-the/README.md).

Optional face and voice recognition, with your own files:

```powershell
.venv-tts\Scripts\python faces.py --fetch
.venv-tts\Scripts\python faces.py enroll YourName photo1.jpg photo2.jpg
.venv-tts\Scripts\python voice_id.py --fetch
.venv-tts\Scripts\python voice_id.py enroll YourName my_voice.wav
```

Ask people before you add their face or voice.
