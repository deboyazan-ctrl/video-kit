# What this project learned the hard way

Read this before starting another video. Every entry cost at least an hour,
most cost a day, and several were found by the client rather than by us.

<!-- index:start -->

## Index, by what you see

- [A dissolve curve that never reaches 1 has not measured a dissolve](#a-dissolve-curve-that-never-reaches-1-has-not-measured-a-dis) — *Measuring*
- [Correlation does not prove geometry](#correlation-does-not-prove-geometry) — *Measuring*
- [A residual in levels is not a geometry test](#a-residual-in-levels-is-not-a-geometry-test) — *Measuring*
- [Any correction measured against the reference frame must return 1.000 at the reference frame](#any-correction-measured-against-the-reference-frame-must-ret) — *Measuring*
- [A registration number without its correlation beside it means nothing](#a-registration-number-without-its-correlation-beside-it-mean) — *Measuring*
- [A claimed 'black and white' section is actually black and white when asked for, but something about it still feels off next to a reference clip's own black and white](#a-claimed-black-and-white-section-is-actually-black-and-whit) — *Patching*
- [Lifting a figure off the ground in a still leaves ghost legs, or a smear, or a stranger copied into the gap](#lifting-a-figure-off-the-ground-in-a-still-leaves-ghost-legs) — *Patching*
- [Deleting text leaves a BRIGHT ghost; replacing it usually does not](#deleting-text-leaves-a-bright-ghost-replacing-it-usually-doe) — *Patching*
- [Subtraction is only exact on the reference frame](#subtraction-is-only-exact-on-the-reference-frame) — *Patching*
- [A blur removes detail, not a brightness offset](#a-blur-removes-detail-not-a-brightness-offset) — *Patching*
- [Erase rects belong to the plate they were measured on](#erase-rects-belong-to-the-plate-they-were-measured-on) — *Patching*
- [An erase has to fade with the shot](#an-erase-has-to-fade-with-the-shot) — *Patching*
- [A mask grown after it is clipped to its box reaches past the box](#a-mask-grown-after-it-is-clipped-to-its-box-reaches-past-the) — *Patching*
- ["Hugging the strokes" can quietly be a rectangle](#hugging-the-strokes-can-quietly-be-a-rectangle) — *Patching*
- [One homography does not fit a sheet that bends](#one-homography-does-not-fit-a-sheet-that-bends) — *Patching*
- [A scorer that rejects out-of-frame samples will shear the quad instead of moving it](#a-scorer-that-rejects-out-of-frame-samples-will-shear-the-qu) — *Patching*
- [The client says a caption is 'written backwards' after a round that only changed spelling, and the next round that only removed motion does not satisfy them either](#the-client-says-a-caption-is-written-backwards-after-a-round) — *Image models*
- [Given a whole frame it re-typesets; given a tight crop it reproduces](#given-a-whole-frame-it-re-typesets-given-a-tight-crop-it-rep) — *Image models*
- [It will not stay inside the frame unless told, and often not then](#it-will-not-stay-inside-the-frame-unless-told-and-often-not-) — *Image models*
- [A line set to the full width of the crop cannot be patched](#a-line-set-to-the-full-width-of-the-crop-cannot-be-patched) — *Image models*
- [Check the spelling every round](#check-the-spelling-every-round) — *Image models*
- [Not every fix needs a round](#not-every-fix-needs-a-round) — *Image models*
- [A clip reports many shots of suspiciously equal length, and the cut rate drives a decision](#a-clip-reports-many-shots-of-suspiciously-equal-length-and-t) — *Working*
- [The lessons index has fewer rows than the file has entries, and nothing says so](#the-lessons-index-has-fewer-rows-than-the-file-has-entries-a) — *Working*
- [A remux with -c:v copy -c:a copy -shortest comes out a few frames shorter than the video actually is](#a-remux-with--cv-copy--ca-copy--shortest-comes-out-a-few-fra) — *Working*
- [An ffmpeg command meant to pad an MP3's audio with silence fails while trying to encode video at some odd resolution, or an apad without a limit runs until the disk fills up](#an-ffmpeg-command-meant-to-pad-an-mp3s-audio-with-silence-fa) — *Working*
- [A render freezes solid for a long stretch (more than a second), not the brief stutter plain slow motion gives](#a-render-freezes-solid-for-a-long-stretch-more-than-a-second) — *Working*
- [A render has an audio track and plays silent](#a-render-has-an-audio-track-and-plays-silent) — *Working*
- [The model and font hosts are refused (403 from the egress proxy) so transcription cannot start](#the-model-and-font-hosts-are-refused-403-from-the-egress-pro) — *Working*
- [A still-plus-audio build with -loop 1 and -shortest runs for minutes and the file keeps growing](#a-still-plus-audio-build-with--loop-1-and--shortest-runs-for) — *Working*
- [A git checkout or merge makes render_chain re-render everything](#a-git-checkout-or-merge-makes-renderchain-re-render-everythi) — *Working*
- [Verify every render's frame count before anything reads it](#verify-every-renders-frame-count-before-anything-reads-it) — *Working*
- [Two guards with different thresholds will eventually disagree](#two-guards-with-different-thresholds-will-eventually-disagre) — *Working*
- [The picture is the judge, not the percentage](#the-picture-is-the-judge-not-the-percentage) — *Working*
- [Carry an accepted edit across shots instead of regenerating it](#carry-an-accepted-edit-across-shots-instead-of-regenerating-) — *Working*
- [One caption line out of several reads as scrambled letters, while every other line in the same file renders perfectly](#one-caption-line-out-of-several-reads-as-scrambled-letters-w) — *Lyrics*
- [A web-font build of an Arabic face draws boxes for some letters while the font passes a codepoint check](#a-web-font-build-of-an-arabic-face-draws-boxes-for-some-lett) — *Lyrics*
- [The reference's ending is read as fast clips when it is a run of still frames, or the other way round](#the-references-ending-is-read-as-fast-clips-when-it-is-a-run) — *Cutting to a reference*
- [Every proxy of a reference-matched cut comes back with a structural note (too slow, repeats, wrong moment) and none of them lands](#every-proxy-of-a-reference-matched-cut-comes-back-with-a-str) — *Cutting to a reference*

<!-- index:end -->

## Measuring

**A dissolve curve that never reaches 1 has not measured a dissolve.**
`analyse_shot.py` mis-read the incoming dissolve on two separate shots, once
returning 844-907 for a transition that is really 826-850, with a curve that
peaked at 0.15. It happens when the two shots do not differ strongly enough in
the patches it picks. Measure by hand against a frame deep inside each shot,
on whatever actually differs - the typewriter's orange body, the invitation's
white paper - and rescale the ends onto 0 and 1.

**Correlation does not prove geometry.** A tracker reported 0.95-0.97 through
frames where the printed date was 9 px out at one end and 1.3 px at the other.
A shear preserves most of the structure, so it correlates well. Measure the
error in PIXELS, on a feature you can find independently, before trusting a
track.

**A residual in levels is not a geometry test.** The "warp a frame back onto
the reference and difference it" test grew smoothly with distance from the
reference on two different tracks, which looked exactly like accumulating
drift. It was candle flicker. Pixels settled it in one run.

**Any correction measured against the reference frame must return 1.000 at the
reference frame.** The warp is the identity there. `measure_ink_gain.py` warns
when a neighbouring frame drifts more than 6% because a confident 0.80, which
was really warp softening, once made a ghost worse when applied.

**A registration number without its correlation beside it means nothing.** A
check box reading "10.6 px" at correlation 0.17 is sitting on blurred
background and measuring noise. Three boxes, and discard the ones that do not
correlate.

## Patching

**A claimed 'black and white' section is actually black and white when asked for, but something about it still feels off next to a reference clip's own black and white**  
  Looks like: The two clips just have different footage, lighting or cameras - nothing to measure  
  Settled by: Per-frame R/luma, G/luma, B/luma in the reference's own 'B&W' blocks came out to 1.015 / 0.996 / 0.978 - not 1.000/1.000/1.000 - and the SAME ratio held across four separate B&W blocks in the same clip. A plain desaturate (hue=s=0, or any R=G=B conversion) throws this away  
  Do: Before matching a 'black and white' look, measure the channel-to-luma ratios of a few of its own frames. A flat 1:1:1 confirms neutral; anything else is a deliberate tone (warm/cool) that a neutral desaturate will not reproduce, however close it looks at a glance  
  Seen in: a reel with a beat-synced colour flash and slow motion  
  *2026-11-28*


**Lifting a figure off the ground in a still leaves ghost legs, or a smear, or a stranger copied into the gap**  
  Looks like: GrabCut with a box around the figure will find the figure  
  Settled by: GrabCut dropped the bare legs against sand on every try (skin and sand are the same colour) and once took the whole sea. A mask from clothing darkness plus a skin-colour test got the full figure; filling the gap by cloning the same rows sideways pulled a swimmer into it; a second frame of the same take, aligned on the sand by phase correlation (response 0.77, shift 8 and 26 px), filled it cleanly  
  Do: Mask by colour classes you can name, not by a box. Fill from another frame of the same take aligned on something static, not from neighbouring pixels. Check the fill on its own before compositing  
  Seen in: a reel cut to match a reference, dropped  
  *2026-11-16*


**Deleting text leaves a BRIGHT ghost; replacing it usually does not.** Where
new ink covers old, a small error is hidden. Where text is removed outright -
or where the new line is shorter than the old and its ends are exposed - the
plate's paper is brighter than the real paper underneath, so subtracting takes
away more than is there and the old words print back lighter than the page.
The client found three of these in one pass.

**Subtraction is only exact on the reference frame.** That is the root of the
ghosting above. The cure is `erase_first`: blur the old lettering away per
frame, which works off each frame's own paper and is therefore exact
everywhere, and give the patch a baseline that already has it blurred
(`erase_plate.py`) so it has nothing left to remove.

**A blur removes detail, not a brightness offset.** Blurring over an existing
bright ghost spreads it into a soft smudge and does not clear it. The blur has
to be the thing that removes the original ink, not a patch over the damage.

**Erase rects belong to the plate they were measured on.** Reusing rects from a
previous plate cut the first two letters off a word, because that round set the line at
217-476 where the previous one had 256-466. Re-measure the old line and the new
line every time a plate changes.

**An erase has to fade with the shot.** At full strength through a dissolve it
strips the old text out while the patch is still at 20%, leaving grey smudges;
after the shot ends it keeps scrubbing whatever the next shot puts under those
coordinates. Scale it by the blend curve.

**A mask grown after it is clipped to its box reaches past the box.** Measured
at 1.00 nine pixels below a box ending at y=385. If the plate stops at the box
edge, the patch ends under a mask still at half strength - a step in the
difference, which no amount of feathering the mask will soften. Make the
carried region larger than the core box.

**"Hugging the strokes" can quietly be a rectangle.** At threshold 10 the mask
covered 94% of its box: regenerated paper grain stands out from its own local
blur nearly everywhere. Check the percentage, not the name of the option.

**One homography does not fit a sheet that bends.** Solving on a whole envelope
gave 0-1.4 px at the wax seal and 20-30 px at the lettering. Solve on the part
being patched.

**A scorer that rejects out-of-frame samples will shear the quad instead of
moving it.** Where the surface runs off the edge of the picture, score on the
samples that do land inside. This was worth 9 px.

## Image models

**The client says a caption is 'written backwards' after a round that only changed spelling, and the next round that only removed motion does not satisfy them either**  
  Looks like: They mean the words are in the wrong order, or still want less motion  
  Settled by: The actual fault was one line's letters rendering scrambled (a Spacing bug, not an ordering or motion problem) - seeing it broken on the one line they noticed first reads as 'the whole thing is backwards' and 'nothing changed', because the obvious-looking wrong line overshadows everything that was actually fixed  
  Do: When feedback keeps repeating after a fix that should have addressed it, re-open and zoom into the exact frame and line they are pointing at before changing anything else - a single visibly broken line can make an otherwise-correct batch read as entirely untouched  
  Seen in: a slow-motion romantic reel with eight lyric cues  
  *2026-12-02*


**Given a whole frame it re-typesets; given a tight crop it reproduces.** But a
crop that is all paper with no edge in it reads as a photograph of a card, and
it will draw an edge. Say "this is a close-up detail cropped from a larger
photograph, the paper continues past all four edges, do not draw one".

**It will not stay inside the frame unless told, and often not then.** Two
plates came back rescaled and shifted by 4-9 px despite explicit instructions.
`align_cards.py` can solve that out afterwards - a scale-and-shift search
scored on features that are supposed to be unchanged, excluding the lettering.

**A line set to the full width of the crop cannot be patched.** Its ends sit
outside the plate, where no mask can reach. Ask for the text to be split across
more lines, within the card's own margins - not merely "smaller".

**Check the spelling every round.** Over four rounds on one card it invented a
word that was in no brief, added diacritics the original had none of,
misspelt another word by a single letter, and printed the date twice. Each
round fixed one thing and broke
another. Decide what the plate must contain, then verify it against that list.

**Not every fix needs a round.** A duplicated line that lands on blank paper
can be erased. A plate that is geometrically wrong can be realigned. Ask for a
new plate only for what is actually in the lettering.

## Working

**A clip reports many shots of suspiciously equal length, and the cut rate drives a decision**  
  Looks like: The footage is a montage cut on a steady rhythm  
  Settled by: Eleven shots on a 25 s clip, nine of them 1.40 s to the frame, spread under 1 percent. Real cuts are never that even. The contact sheet showed one continuous drive through rain: the windscreen wiper was throwing the frame difference  
  Do: Flag shot lengths whose spread is under about 8 percent as periodic motion, not editing, and look at the sheet before using any cut number. Anything cyclic in frame - a wiper, a strobe, a passing fence - does this  
  Seen in: scene_brief.py, on a rain driving clip  
  *2026-12-03*


**The lessons index has fewer rows than the file has entries, and nothing says so**  
  Looks like: The index is complete - the script rebuilt it and printed a count  
  Settled by: 35 entries in the file against 33 in the index. The two missing ones were written as prose, so their bold title opened on one line and closed on the next, and a line-by-line parser never saw them. The count printed was of what the parser found, so it agreed with itself through thirteen rebuilds  
  Do: Count the source, not the parser's output, and exit non-zero when they differ. Any index, manifest or summary built by scanning should be checked against the thing it claims to summarise  
  Seen in: video-editing-kit, applying three sets of lessons from mobile sessions  
  *2026-11-29*


**A remux with -c:v copy -c:a copy -shortest comes out a few frames shorter than the video actually is**  
  Looks like: The source video itself was a few frames short  
  Settled by: The video was 319 frames before this remux and 315 after, for an audio stream only 0.00034 s shorter than the video - nowhere near enough to explain 4 dropped frames (133 ms)  
  Do: Don't cut a stream-copied remux to length with -shortest. Compute the exact frame-accurate duration and pass it as -t instead; it kept all 319 frames  
  Seen in: a reel with a beat-synced colour flash and slow motion  
  *2026-11-28*


**An ffmpeg command meant to pad an MP3's audio with silence fails while trying to encode video at some odd resolution, or an apad without a limit runs until the disk fills up**  
  Looks like: The audio filter itself is broken, or the disk is just too small for this job  
  Settled by: Two separate failures from the same root causes: (1) apad with no 'whole_dur'/'pad_dur' bound, combined with -shortest inside a filter_complex, kept padding past where -shortest should have cut it off and filled the disk before it ever got there; (2) running an audio-only apad command against an MP3 that carries embedded cover art (an mjpeg video stream) made ffmpeg try to transcode that image as video and fail on its odd dimensions  
  Do: Always give apad an explicit whole_dur (or pad_dur) - never rely on -shortest to stop an open-ended filter. Always add -vn to an audio-only ffmpeg command on a file that might carry embedded art  
  Seen in: a reel with a beat-synced colour flash and slow motion  
  *2026-11-28*


**A render freezes solid for a long stretch (more than a second), not the brief stutter plain slow motion gives**  
  Looks like: The slow-motion factor is too extreme, or the source footage itself has a frozen moment  
  Settled by: Frame-by-frame pixel diff showed 0.000 difference for 1.83 s straight (55 identical frames) - far longer than either of the two 0.3-1.0 s slow-motion windows that were the only intended source of any stutter. Rebuilding the same effect as ONE video stream (colour and speed changes baked in together, nothing overlaid) brought the longest frozen run down to 0.13 s, matching natural stillness  
  Do: Never overlay a separately pre-rendered plate onto a stream that is ALSO being retimed (cut/speed) in the same EDL, even if both are put through matching speed operations in separate passes - they can still drift out of frame-sync once concat and overlay interact. Bake every per-range effect (colour, speed, both together) into one continuous asset before it ever reaches a cut/speed/overlay operation  
  Seen in: a reel with a beat-synced colour flash and slow motion  
  *2026-11-28*


**A render has an audio track and plays silent**  
  Looks like: The song file or the mux is broken  
  Settled by: volumedetect: mean -91 dB on the render, -17 dB on the base and the song. With 'audio: keep' the executor reads sound from the first kept segment's start in the base, and that segment sat at 15.8 s, past the end of a 12.9 s song  
  Do: When the base carries a song for 'audio: keep', the first kept piece starts at base t=0. Run volumedetect on every proxy; it costs two seconds  
  Seen in: a reel cut to match a reference, dropped  
  *2026-11-16*


**The model and font hosts are refused (403 from the egress proxy) so transcription cannot start**  
  Looks like: Time the lines by hand from the lyric sheet  
  Settled by: The small CTranslate2 int8 model and five Arabic web fonts were all on a package registry the proxy allowed; the transcript it produced matched the client's lines phrase for phrase, with starts within 0.2 s of the RMS troughs  
  Do: Before hand-timing, check the registries the proxy does allow for a packaged copy of the model and fonts. Verify the model's checksum, keep it under models/ (ignored), and feed the decoded wav as an array if the venv's PyAV rejects faster-whisper's open() kwargs  
  Seen in: a lyric video from one still  
  *2026-11-16*


**A still-plus-audio build with -loop 1 and -shortest runs for minutes and the file keeps growing**  
  Looks like: The slow preset is just slow on a tall frame  
  Settled by: 528 frames at 1080x1920 should take well under a minute; the run passed 5 minutes and 26 MB, so -shortest was not stopping the looped image  
  Do: Pin the output with -t equal to the audio span instead of relying on -shortest, then verify the frame count (528 at 30 fps for 17.6 s)  
  Seen in: a lyric video from one still  
  *2026-11-16*


**A git checkout or merge makes render_chain re-render everything**  
  Looks like: Something in the recipes changed and the outputs are stale  
  Settled by: Compare the recipe's mtime against the render's - git rewrites file times on checkout, so every recipe looks newer than its output even when its contents are identical  
  Do: Nothing. The freshness check errs towards re-rendering, which is the safe direction. If the renders are known good, pass --from to start past them.  
  Seen in: video-editing-kit, after merging save-thesis-project  
  *2026-11-15*


**Verify every render's frame count before anything reads it.** A composite can
die partway and leave a playable file. One did, with 289 frames instead of
2089, and eleven scenes were built on top of it before anyone noticed.
`render_chain.py` now counts.

**Two guards with different thresholds will eventually disagree.** A mask
peaking at 0.005 passed a `> 0.001` check and handed an empty array to the
code behind it.

**The picture is the judge, not the percentage.** `check_coverage.py` reports a
share of uncovered ink, and paper grain inflates it; the red-marked image it
writes is what finds the stroke that fell between two boxes.

**Carry an accepted edit across shots instead of regenerating it.** The same
card appears in two shots; `align_cards.py --replace` moved the approved plate
into the second one and kept them identical. Replacing a region needs far less
precision than differencing it, because the old content is buried rather than
cancelled - but it still needs an accurate track.

## Lyrics

**One caption line out of several reads as scrambled letters, while every other line in the same file renders perfectly**  
  Looks like: The text itself has a typo, or the font is missing a glyph for that specific word  
  Settled by: The broken line's raw .ass text was checked byte by byte and was perfectly correct logical-order Arabic. Isolated in a one-line test file, it rendered fine at Spacing=0 and scrambled at Spacing=1, with no other change - same font, same text, same alignment  
  Do: Never set a non-zero ASS Spacing value on a style used for Arabic (or any complex-shaped RTL) text with this libass/HarfBuzz build - it reorders the shaped glyphs. Leave it at 0 and adjust the look some other way (fontsize, Outline, a wider MarginL/R)  
  Seen in: a slow-motion romantic reel with eight lyric cues  
  *2026-12-02*


**A web-font build of an Arabic face draws boxes for some letters while the font passes a codepoint check**  
  Looks like: The text has a stray character, or libass is not shaping Arabic  
  Settled by: Every codepoint in the lines was in the font's cmap, yet three of five fonts fetched as web subsets (woff2 converted to ttf) drew boxes exactly where a GSUB rule lands - lam-alef, hamza forms, some joins. Two full builds of other faces drew every letter from the same ASS file  
  Do: Render one test frame with the actual lines in every candidate font before choosing, and look at it. A cmap check does not catch a subset whose GSUB points at glyphs that were stripped  
  Seen in: a lyric video from one still  
  *2026-11-16*

## Cutting to a reference

**The reference's ending is read as fast clips when it is a run of still frames, or the other way round**  
  Looks like: Frames pulled every half second look like short clips, so they are cut as clips  
  Settled by: Eight end frames of the reference each showed the subject airborne in a different pose at the cut times 9.30, 9.77, 10.20, 10.57, 11.03, 11.50, 11.90, 12.30 s; with cuts 0.4 s apart a half-second sampling cannot tell a held frame from motion. One sentence from the client settled it  
  Do: Sample the reference at its own cut rate or faster, and describe the structure back to the client in one line per part, with the lyric words each part starts and ends on, before cutting anything  
  Seen in: a reel cut to match a reference, dropped  
  *2026-11-16*


**Every proxy of a reference-matched cut comes back with a structural note (too slow, repeats, wrong moment) and none of them lands**  
  Looks like: The client is changing their mind, or the edit choices are wrong  
  Settled by: The reference's first act was 9.3 s of one continuous in-place performance; the two takes held about 2.0 s of airborne and kick moments and 5 s of anything that was not walking. The gap was 4:1 before the first cut was made  
  Do: Before the first proxy, write the reference as a list of parts with durations, and beside each part the seconds of matching footage that exist. If a part is short by more than a fifth, say so then and ask for footage or a different structure. Nine proxies went by before that sum was written down  
  Seen in: a reel cut to match a reference, dropped  
  *2026-11-16*
