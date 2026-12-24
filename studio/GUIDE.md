# Zuzu & Jugnu studio guide

Vertical 1080x1920, 30 fps, 40-60 s, English, ages 2-6. Read this fully before making an episode.

## Characters (never change their look)
- **Zuzu**: baby markhor, brown fur, spiral horns, red scarf with yellow dots. Cheerful, curious, hops.
- **Jugnu**: blue-purple firefly, green eyes, glowing tail. Clever, calm, kind.
- Voices (Kokoro v0.19): Zuzu sid 4, pitch 1.2, speed .79. Jugnu sid 7, pitch 1.36, speed .73. Spell names "Zoozoo" and "Joognoo" for the voice tool only. New characters: other sids (1, 3, 8) with their own pitch.

## How an episode is made
1. `sh setup.sh` (downloads the voice models and Blender's Python module).
2. `voiceNN.py` (copy voice01.py): the lines. Keep lines short; use `(who, text)`.
3. Any new 3D model: copy the pattern in `props.py` (simple sprites) or `zuzu.py` (furry, talking, turning head). Helpers are in `lib.py` and `setup.py` (`sph`, `tube`, `cap`, `fuse`, `fur`, `mat`, `eyemat`, `crop`, `shot`). Test with quality .3 first, look at the image, then render at 1. Images go to `sp/`. Names listed in `done.txt` are skipped.
4. `epNN.py` (copy ep01.py): timing, camera keys, poses, props, text. `python3 epNN.py build` (makes tab.npz, then tl.json for the sound), `python3 mix.py x`, `python3 epNN.py still sheet.jpg "t1,t2,..."` and LOOK at the sheet, then render both halves in parallel: `python3 epNN.py r 0 & python3 epNN.py r 1; wait` (about 4 min).
5. Join: concat s0.mp4 and s1.mp4 with `-c:v copy`, add mix.wav with `loudnorm=I=-15:TP=-1.5`, `-movflags +faststart`. The file must stay under 100 MB.
6. `python3 check.py file.mp4`: jumps must be empty and the transcript must match the script. Look at 12+ frames.

## Render cost on this 2-core machine without a GPU
One furry sprite about 35 s, a head turn set (7 angles x 7 states) about 15 min, a non-furry sprite about 12 s, a full background layer 40-100 s. For a new talking character use 3 angles (-16, 0, 16) and fewer states. For night, colour-grade the existing layers darker and bluer instead of re-rendering. Keep all new rendering for one episode under about 40 minutes.
Run long renders in the background and wait with calls under 10 minutes. Never wait with `pgrep -f name` inside a shell whose own command line contains that name: it matches itself.

## Quality rules
- Smooth easing everywhere (`io`, `back`); no value may jump between frames.
- Nothing important hidden behind another character or under text. Keep text above y=600 and keep the bottom 300 px and right 120 px free of anything essential.
- Reuse the meadow, but vary the camera, light, props and story so that episodes are not copies of each other.
- End by naming the next episode.

## Safety rules for young children
- Gentle only: no fear, danger, violence, insults, medicine, brands, real people or existing characters, songs or melodies.
- No unsafe behaviour a child could copy (water without an adult, climbing, eating wild plants, going off alone). A lost character stays put and asks for help.
- No request to subscribe, comment or buy.
- If the finished video fails a check and cannot be fixed, do not upload it.

## Upload queue
Upload in episode order, using progress.json. Once no older episode is waiting, also upload the episode you just made if the connector still allows an upload today. On Windsor's free plan the limit is 1 YouTube upload per day (resets at midnight Pacific Time), so finished episodes may wait as "made". Keep making episodes, but if 6 or more are waiting, make no new one: upload what is allowed and tell Farooq.
