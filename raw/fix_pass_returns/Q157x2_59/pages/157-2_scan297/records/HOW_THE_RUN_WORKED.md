# How the run worked: Q157x2_59_157-2_297

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_59_157-2_297

Page: cote 157-2, scan 297. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:48 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=20
2026-12-03 15:56:09 UTC  CROP  P01 P01_c01.jpg scan_box=866,45,1270,137 size=700x159
2026-12-03 15:56:10 UTC  CROP  P02 P02_c01.jpg scan_box=471,199,718,290 size=700x258
2026-12-03 15:56:10 UTC  CROP  P04 P04_c01.jpg scan_box=532,308,756,423 size=700x359
2026-12-03 15:56:11 UTC  CROP  P04 P04_c02.jpg scan_box=876,306,1187,409 size=700x232
2026-12-03 15:56:11 UTC  CROP  P05 P05_c01.jpg scan_box=823,509,1012,584 size=700x278
2026-12-03 15:56:12 UTC  CROP  P07 P07_c01.jpg scan_box=658,893,1053,991 size=700x174
2026-12-03 15:56:12 UTC  CROP  P13 P13_c01.jpg scan_box=388,1269,632,1371 size=700x293
2026-12-03 15:56:13 UTC  CROP  P17 P17_c01.jpg scan_box=955,1643,1447,1745 size=700x145
2026-12-03 15:56:13 UTC  CROP  P20 P20_c01.jpg scan_box=1073,2116,1233,2233 size=700x512
2026-12-03 15:56:14 UTC  CROP  P20 P20_c02.jpg scan_box=819,2027,1008,2110 size=700x307
2026-12-03 15:57:49 UTC  READINGS  places=8 letters=8 seen_sha256=e8ff4a9c65181c45238cdeaaef29ab33b50e1217e87d4c4f226a694bcd9583f8
2026-12-03 16:00:43 UTC  CROP  X01 X01_c01.jpg scan_box=285,540,496,646 size=700x352 on=G02
2026-12-03 16:03:28 UTC  APPLY  places=8 changed=8 page_sha256=cc43a86eaf3aa107c5305031e0bb5cb7a92c4f5185ab6c4696d84fd659f92058 answers_sha256=4809b28c7006aab70cbcf5daa31076810572ca5e8252b04dbfabc91e7e33b7fb unknown_commands=0
2026-12-03 16:03:28 UTC  DONE  all conditions hold
2026-12-03 16:11:09 UTC  DONE  all conditions hold
```
