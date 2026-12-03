# How the run worked: Q32_01_32_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_01_32_017

Page: cote 32, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:34 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=8
2026-12-03 15:50:23 UTC  CROP  P02 P02_c01.jpg scan_box=325,115,435,181 size=700x420
2026-12-03 15:50:24 UTC  CROP  P03 P03_c01.jpg scan_box=496,102,640,164 size=700x301
2026-12-03 15:50:24 UTC  CROP  P05 P05_c01.jpg scan_box=83,176,243,236 size=700x262
2026-12-03 15:50:24 UTC  CROP  P06 P06_c01.jpg scan_box=240,182,345,230 size=700x320
2026-12-03 15:50:24 UTC  CROP  P07 P07_c01.jpg scan_box=429,172,515,223 size=700x415
2026-12-03 15:50:25 UTC  CROP  P08 P08_c01.jpg scan_box=620,152,723,231 size=700x537
2026-12-03 15:50:25 UTC  CROP  X01 X01_c01.jpg scan_box=632,77,791,161 size=700x370 on=G01
2026-12-03 15:50:25 UTC  CROP  P01 P01_c01.jpg scan_box=1504,10,1615,97 size=700x549 on=page
2026-12-03 15:51:42 UTC  READINGS  places=6 letters=11 seen_sha256=7b9eac67ef793aa4d3c382fe8f85678e8a22db9349803cca4c962b7e558168ef
2026-12-03 15:52:55 UTC  APPLY  places=6 changed=4 page_sha256=d53766eed0aae1afd48122099f0cd03e01a7895a5a263a835079229c0240d064 answers_sha256=ab17df9482cbd80d2427c8f02641d7e061814230b0c1043e8ec6192b764dac3f unknown_commands=0
2026-12-03 15:52:55 UTC  DONE  all conditions hold
2026-12-03 15:54:48 UTC  DONE  all conditions hold
```
