#!/bin/sh
# Run once in a fresh workspace, from this folder. Python 3.13 is needed for bpy.
set -e
pip install --break-system-packages -q numpy soundfile cairocffi opencv-python-headless "sherpa-onnx==1.12.40" "bpy==5.3.1"
pip install --break-system-packages -q --no-deps tinysoundfont
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
mkdir -p m sp au
[ -d m/kokoro-en-v0_19 ] || curl -sL $B/tts-models/kokoro-en-v0_19.tar.bz2 | tar xj -C m
[ -d m/sherpa-onnx-whisper-base.en ] || curl -sL $B/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C m
ls /usr/share/sounds/sf2/TimGM6mb.sf2; fc-list | grep -m1 "Comic Relief"
echo SETUP OK
