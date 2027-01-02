# Zuzu & Jugnu studio guide

Vertical 1080x1920, 30 fps, 60 s (58-60 s), simple international English. Read this fully before making a video. Farooq's channel is called ZUZU & JUGNU (@ZUZUJUGNU).

## Characters (never change their look)
- **Zuzu**: baby markhor, brown fur, spiral horns, red scarf with yellow dots. Cheerful, curious, hops.
- **Jugnu**: blue-purple firefly, green eyes, glowing tail. Clever, calm, kind.
- **Pashmi** (from Ep 2): baby bunny, white fur with one peach patch around her left eye (right side of the picture), blue eyes, pink nose, two small teeth, teal neckerchief with cream dots. Shy, sweet, brave. Voice sid 3, pitch 1.42, speed .72; write "Pashmee" for the voice tool.
- **Mama Bunny** (from Ep 2): brown fur, cream face, brown eyes, lashes, pink flower by her ear, plum neckerchief. Warm and calm. Voice sid 8, pitch 1.06, speed .86.
- **Laddu** (from Ep 5): yellow duckling, cream tummy, big brown eyes, orange beak and webbed feet, three soft curls on his head, blue bow tie with white dots. Playful and giggly, loves hide and seek; a boy ("he"). Voice sid 0, pitch 1.45, speed .70; write "Luddoo" for the voice tool.
- **Noori** (from Ep 6): lilac owl with a cream face, amber eyes, short ear tufts, small feather marks on her tummy, mint and cream striped scarf. Wise and playful; a girl ("she"). Voice sid 1, pitch 1.18, speed .80; write "Nooree" for the voice tool.
- **Pista** (from Ep 6): orange-red squirrel, cream face and tummy, green eyes, big curled tail with a cream tip, acorn cap as a hat, green leaf kerchief. Lively and busy; a boy ("he"). Voice sid 6, pitch 1.75, speed .62; write "Pistah".
- **Boondi** (from Ep 6): sandy baby deer with white spots, big soft ears, brown eyes with lashes, yellow bow. Gentle and shy; a girl ("she"). Voice sid 8, pitch 1.40, speed .72; write "Boondee".
- Voices (Kokoro v0.19): Zuzu sid 4, pitch 1.2, speed .79. Jugnu sid 7, pitch 1.36, speed .73. Spell names "Zoozoo" and "Joognoo" for the voice tool only. New characters: other sids (1, 3, 8) with their own pitch.

## How an episode is made
1. `sh setup.sh` (downloads the voice models and Blender's Python module).
2. `voiceNN.py` (copy voice01.py): the lines. Keep lines short; use `(who, text)`.
3. Any new 3D model: copy the pattern in `props.py` (simple sprites) or `zuzu.py` (furry, talking, turning head). Helpers are in `lib.py` and `setup.py` (`sph`, `tube`, `cap`, `fuse`, `fur`, `mat`, `eyemat`, `crop`, `shot`). Test with quality .3 first, look at the image, then render at 1. Images go to `sp/`. Names listed in `done.txt` are skipped.
4. `epNN.py` (copy ep01.py): timing, camera keys, poses, props, text. `python3 epNN.py build` (makes tab.npz, then tl.json for the sound), `python3 mix.py x`, `python3 epNN.py still sheet.jpg "t1,t2,..."` and LOOK at the sheet, then render both halves in parallel: `python3 epNN.py r 0 & python3 epNN.py r 1; wait` (about 4 min).
5. Join: concat s0.mp4 and s1.mp4 with `-c:v copy`, add mix.wav with `loudnorm=I=-15:TP=-1.5`, `-movflags +faststart`. The file must stay under 100 MB.
6. `python3 check.py file.mp4`: jumps must be empty and the transcript must match the script. Look at 12+ frames.

### Faster way, from Episode 2 on
Copy `lines02.py` (script), `voice02.py`, `ep02.py` and `cover02.py`; `eng.py` holds everything shared: `CAST=('pa','ma')` loads the bunnies, `bunny()`, `zuzu()`, `jugnu()`, `keyp()` (eased keys), `hop()`, `heart`, word-timed captions with a soft change, and `run()`. Import only the bunnies an episode needs (memory). Then: `python3 epNN.py build`, `python3 mix.py x`, `python3 epNN.py still sheet.jpg "t1,ST[3]+.5,..."`, look, render both halves, `sh join.sh ../videos/file.mp4`, `python3 check.py`. `bunny.py` builds both bunnies (about 4 min each) and is the pattern for new furry characters.
In tl.json `bpm`, `tr` (key), `lead` (instrument) and `gain` make the music differ between episodes.
**Soft nature sounds (Farooq's wish, 28 December 2026, from Episode 5 on):** every episode gets a quiet background layer that fits its scene. In epNN.py add `amb=[[start,end,kind],...]` to the tl.json line; kinds are breeze, birds, rain, stream and night (`amb.py`, made from code, no recordings). They must be soft and pleasant, never annoying or loud: use one or two kinds at a time, usually breeze plus birds by day and night alone after dark; keep the levels in `LEV` or lower them, never raise them. They drop further under speech, and birds sing only in pauses. After mixing, run `numcheck.py` to see that every word is still clear.
**Night, dusk and dawn (from Episode 3):** set the global `TINT=(b,g,r)` before drawing and back to None after; `finish(...,leak=0)` removes the warm sun leak. `ep03.py` has night and dusk skies, a rising Sun and a light timeline; `star.py` made `p_star` and `p_moon`.
**Single words need care.** A word generated alone ("One!", "Six!") often gets a stray extra sound and can be heard as another word, even a rude one. After `voiceNN.py`, run `numvoice.py` (slow, over 10 minutes, run it in the background) or `six.py` to cut clean words, then `numcheck.py a b`. Every number must be heard correctly in the final transcript or in a clip of the final mix. For Episode 3 the order is voice03, numvoice, six.
**Rainbow, rain and colour props (Episode 4):** `ep04.py` has `bow()` (six bands that fill from the top), soft rain, `panel()` (a picture card for a simple fact) and a flying drop of colour. `rain.py` made p_carrot, p_leaf, p_wing + p_bfly (butterfly) and p_purple. Keep Jugnu below the big words at the top when the camera moves in.
**Laddu, hiding places and quacks (Episode 5):** `CAST=('du',)` loads him and `duck()` in eng.py draws him; `duck.py` built him (about 8 min) and also made du_tail and p_foot. `hide.py` made the open umbrella (p_umb, p_shaft) and the basket (p_bask front, p_baskin back: draw Laddu between them). `SHUT['Z']` and `SHUT['J']` = 1 keep Zuzu's and Jugnu's eyes closed. The voice tool cannot say "quack": use the sound effect `[time,'quack']` in fx and leave the word out of the lines. `card()` in ep05.py makes small picture cards for a recap. `captions.__defaults__=(20,)` shortens caption lines that are too wide.
**Forest, animal calls and quiz cards (Episode 6):** `CAST=('ow','sq','fw')` loads Noori, Pista and Boondi; `friend()` in eng.py draws them (`turn` 0-180 turns Noori's head to the back, `tail` waves Pista's tail). `forest.py owl|squirrel|fawn` built them (first test with Q .3, view with `pvf.py`; at full quality all three took about 28 min on two cores). `trees.py` made p_tree, p_oak (with Noori's branch), p_stump, p_acorn and the layer b_forest, which replaces `BG['pines']` for a forest scene. Animal calls are sound effects in mix.py: `[time,'hoot']`, `'kuk'` (squirrel), `'bleat'` (baby deer); the music goes down under them. `card(i,on)` in ep06.py makes a question-mark card that turns over to a picture. `sh snd.sh epNN.py` makes the sound before the pictures are ready, and `hear.py` checks every voice line first. Jugnu's voice cannot say "squirrel" or "the owl" clearly: give those words to Zuzu.
**A walk, birthday props and a path (Episode 7):** `wlayer()` in ep07.py makes the meadow wider than the picture (mirrored copies to the right), so the camera can travel from one place to another; `walk()` moves a character in four hops. Give the mountains a very small `pan`, or their seam shows. `earth()` is pasted into the ground plate, so crumbs and footprints can be seen; orange things on the grass get lost among the flowers. `cake.py` made p_cake (star candles, no flames), p_soft (melting icing), p_plate, p_crumb0-2, p_table, p_gift and p_print (all about 4 min). `bunting()` draws the flags, and the confetti is in frame(). Whoever speaks must be in the picture: check a still for every line. Jugnu says "hot sun" as "heart sun": write "sunshine".
**River and instruments (Episode 8):** `river()` in ep08.py draws moving water with a reflection of the scene, no rendering needed: call it after the characters and before anything that stands in the water; `rings()` makes round waves. `river.py` made p_st0-3 (stones), p_rd0-3 (reeds, 0 is the longest), p_spout (bent leaf) and p_drop, all in under 2 minutes. New sounds in mix.py: `stoneK` and `reed_K_D` (K = semitones above C5, D = seconds), `plink`, `clap_`; `solo=[[a,b]]` in tl.json fades the music out while the characters play. `lens()` is a round window for a close look, and `cards()` makes picture cards for a guessing game. Near water a grown-up is always with them. Jugnu's voice says "reeds" as "raids": give that word to Zuzu or Mama Bunny. Keep Jugnu off the other faces: right of Mama at x 885-945, or above Pashmi at (425,900).
**Balloon ride and shapes (Episode 9):** `balloon.py` made p_env (big balloon, origin at its mouth), p_wbf + p_wbb (wide basket, front and back: draw the friends between them), p_shp0-4 (circle, square, triangle, star, heart), p_sbk (small basket with ropes) and p_cl0-2 (clouds), about 8 min in all. In ep09.py `backdrop()` and `front()` let the meadow fall away while the balloon rises (`ALT`), `shapeb()` draws a shape balloon in screen coordinates and lights up its sides or points in time with the voice, `words()` finds the start of each word in a list, and a sweep of clouds hides a change of places. Keep glows weak in front of the bright sky. Jugnu says "heart" as "hood": give that word to Zuzu.
**Everyone together, a present and evening lamps (Episode 10):** `CAST=('pa','du','ow','sq','fw')` loads all five friends at once (two render halves together use about 5 GB of memory, so add no sixth). Layout that fits seven characters: Zuzu, Pashmi, Laddu and Boondi in front (feet y 1640, scales .47-.62), Noori and Pista on stumps behind them (feet y 1142), the box between. `party.py` made p_bigb (big box) and p_lid (30 s). `come()` brings a friend in with three hops, `rope()` draws the string of lamps and `LAMP` holds their centres, `ev` turns day into evening, five stars fill up while the child counts, and `spos()` keeps every shape's path; keep the shapes off the faces. Pashmi's happy jump is a turn of her own camera matrix `M`. Words like "One! Here is Pashmi!" are heard correctly, a number alone is not. Boondi's voice blurs "Wow!" at the start of a line: use "Look!".
A line can also begin with a short stray sound (heard as an extra "As" or "It"): silence the first 90 ms, see the end of `voice04.py`. The voice tool blurs a line that has "me!" at the start, "To find" or "One more"; run `numcheck.py 0 18` before rendering and reword any line that is misheard. If check.py leaves out some lines, listen to that part again in shorter pieces.
Whisper often mishears the names and lines said by two voices at once; every other word must match.

## Render cost on this 2-core machine without a GPU
One furry sprite about 35 s, a head turn set (7 angles x 7 states) about 15 min, a non-furry sprite about 12 s, a full background layer 40-100 s. For a new talking character use 3 angles (-16, 0, 16) and fewer states. For night, colour-grade the existing layers darker and bluer instead of re-rendering. Keep all new rendering for one episode under about 60 minutes.
Run long renders in the background and wait with calls under 10 minutes. Never wait with `pgrep -f name` inside a shell whose own command line contains that name: it matches itself.

## Quality rules
- Smooth easing everywhere (`io`, `back`); no value may jump between frames.
- Nothing important hidden behind another character or under text. Keep text above y=600 and keep the bottom 300 px and right 120 px free of anything essential.
- Reuse the meadow, but vary the camera, light, props and story so that episodes are not copies of each other.
- In Season 1, end by naming the next episode.

## Safety rules for young children
- Gentle only: no fear, danger, violence, insults, medicine, brands, real people or existing characters, songs or melodies.
- No unsafe behaviour a child could copy (water without an adult, climbing, eating wild plants, going off alone). A lost character stays put and asks for help.
- Characters never ask children to subscribe, comment, share or buy. One calm line for parents may go in the description.
- If the finished video fails a check and cannot be fixed, do not upload it.

# Farooq's channel rules (sent 25 December 2026)

## A. Season 1 first
Finish Farooq's own 10-part Zuzu & Jugnu plan in order (progress.json), ages 2-6, using every rule below. Each episode must also teach one clear, true fact or skill.

## B. After Episode 10: topic Shorts, ages 4-12 and families
Mix: 60% educational, 25% funny, 15% moral or motivational; shift the mix only when real channel data supports it.
Weekly shape, as examples and not fixed titles: Mon science, Tue animals, Wed space, Thu human body, Fri comedy, Sat general knowledge, Sun moral story.
Zuzu and Jugnu stay the main hosts. Add original regulars slowly, about one a week, and reuse them: baby panda, funny robot, clever rabbit, friendly dinosaur, kitten, elephant. Their look, voice, colours and personality are written in this guide when first made and never change. They must not resemble any existing character.

**Choosing a topic.** Search the web for current children's and family Shorts topics, Google Trends and popular learning questions. Look at our own results. List 3-5 candidates and score each out of 100: audience interest 25, sharing potential 20, retention potential 20, educational value 15, originality 10, visual entertainment 10. Take the highest that is safe and affordable to render. Scores are estimates: say so. Never invent a trend figure; if there is no evidence, write "no data". Never copy another creator's script, title, design or format.

## C. 60-second structure
- 0-3 s: a strong picture or surprising question. No slow title card at the start; put the title small or later.
- 3-10 s: characters and curiosity. 10-25 s: story and discovery. 25-40 s: explain the idea simply. 40-55 s: surprising true fact or happy reveal. 55-60 s: repeat the lesson, then a natural ending or seamless loop.
Honest hooks only: the video must answer what it asks.

## D. Facts
Check every factual line against two reliable sources (NASA, NOAA, museums, universities, Britannica, WHO, CDC) before recording the voice. Save claims and links in studio/facts/epNN.md. Drop any claim that cannot be confirmed. Health topics stay general, with no medical advice.

## E. Captions
Burn in short, large, readable captions for every spoken line (2-5 words at a time, word-timed to the voice, dark outline), placed around y=1430-1560 and never over a face. Names are spelled Zuzu and Jugnu.

## F. SEO
Title under 100 characters, main keyword first, true to the video; save three alternatives as yt_title_alternatives. Description without emojis: natural keyword-rich first sentence, what children learn, one line for parents, that the cartoon is made with computer animation and computer-generated voices, and 3-5 relevant hashtags. 5-10 relevant tags. No keyword stuffing. Category 1 for stories, 27 (Education) for topic Shorts.
Cover: export a bright 1080x1920 JPEG under 2 MB to covers/ and set it with youtube_update_video_thumbnail; if YouTube refuses, carry on. Playlist: add every Zuzu & Jugnu episode, once it is uploaded, to "Zuzu and Jugnu Full Episodes" (playlist id PLOIRr_97p0_A, plays oldest first). For other videos, if a fitting playlist exists, add the video with youtube_add_video_to_playlist. The connector cannot create playlists or set language or the altered-content label. A clearly animated cartoon normally does not need that label; if a video ever looks realistic, do not publish it until Farooq has set the label.

## G. Publishing directly as public (Farooq's rule, 28 December 2026)
1. Check the plan with get_current_user. Free or trial: 1 upload a day, reset at midnight Pacific Time. That is 13:00 in Pakistan (12:00 in the American summer), so a video uploaded after midnight and before 13:00 Pakistan time uses up the previous evening's upload. On this plan the 3 am run normally has no upload left, so it prepares videos and the evening run uploads. Never look for a way around the limit and never buy a plan.
2. Check the channel's recent videos through the connector so that nothing is posted twice.
3. Upload the lowest-numbered "made" video with privacy_status public and made_for_kids true, and no publish_at: no private or scheduled step. All checks in part I come first, because it is live at once. Set status "uploaded" when the channel shows it as public, save the link and push.
4. At the start of each run, check that the previous video is public. If not, report it.
5. After an unclear or timed-out upload, look at the channel before trying again. Retry a clear temporary error twice at most.
6. Keep one finished video in reserve. On the free plan, make a new one only if fewer than two are waiting after today's upload.

## H. Learning from results
Each evening read, where the connector has it: views, average view duration, percentage viewed, subscribers gained, likes, shares, countries and traffic sources, for 7, 14 and 30 days. Very small numbers prove nothing: say "too early" below about 500 views a video. Report the numbers to Farooq in the run's message. This repo is public, so write only the lesson here ("shorter openings held viewers better"), never the channel's figures.
Every Sunday, add a short review and the next seven topic ideas to studio/ideas.md.

## I. Do not publish if
the video fails check.py, a fact is unconfirmed, a scene could frighten or endanger a child, anything resembles someone else's work, or the file is not the full 58-60 seconds with sound. Fix it, or hold it and tell Farooq. Never buy or fake views, likes or subscribers. Viral results are never promised.

## J. Report after each run
Title, topic, length, main keywords, publishing date and time, YouTube link, upload and public status, estimated topic score, technical issues, how the previous video is doing, how many videos are waiting, and anything Farooq must do. Claim only what was checked.
