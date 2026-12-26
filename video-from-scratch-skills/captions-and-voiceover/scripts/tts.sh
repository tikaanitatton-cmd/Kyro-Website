#!/usr/bin/env bash
# Voiceover from text. Order of preference (pick what is available; never fake a voice-over with a robotic voice for client work):
#   1. Human recording supplied by the client (best).
#   2. A TTS service the user has approved and holds a key for (ElevenLabs, OpenAI TTS, etc.). Ask first: it is paid and sends the script off-machine.
#   3. Local piper:   tts.sh piper  "text" out.wav  model.onnx      (pip install piper-tts; models are free downloads)
#   4. Local espeak-ng (robotic): draft/timing only, to lock edit timing before a real voice is recorded.
set -euo pipefail
mode=${1:?mode: piper|espeak}; text=${2:?text}; out=${3:?out.wav}
case "$mode" in
  piper)  model=${4:?model.onnx}; echo "$text" | piper --model "$model" --output_file "$out" ;;
  espeak) command -v espeak-ng >/dev/null || { echo "espeak-ng not installed (apt-get install espeak-ng)"; exit 2; }
          espeak-ng -v en-au -s 165 -w "$out" "$text" ;;
  *) echo "unknown mode"; exit 1 ;;
esac
ffmpeg -loglevel error -y -i "$out" -ar 48000 -ac 1 "${out%.wav}.48k.wav" && mv "${out%.wav}.48k.wav" "$out"
echo "wrote $out ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")s)"
