# How the run worked: N34_01_34_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_019

Page: cote 34, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:43:40 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=8
2026-12-01 17:44:16 UTC  CROP  P01 P01_c01.jpg scan_box=1245,66,1335,135 size=700x537
2026-12-01 17:44:16 UTC  CROP  P02 P02_c01.jpg scan_box=465,137,632,208 size=700x298
2026-12-01 17:44:17 UTC  CROP  P05 P05_c01.jpg scan_box=913,357,1504,458 size=700x120
2026-12-01 17:44:18 UTC  CROP  P06 P06_c01.jpg scan_box=920,451,1144,534 size=700x259
2026-12-01 17:44:19 UTC  CROP  P10 P10_c01.jpg scan_box=1391,889,1648,990 size=700x275
2026-12-01 17:44:20 UTC  CROP  P13 P13_c01.jpg scan_box=250,1134,396,1257 size=700x590
2026-12-01 17:44:21 UTC  CROP  P13 P13_c02.jpg scan_box=385,1141,523,1228 size=700x441
2026-12-01 17:44:22 UTC  CROP  P14 P14_c01.jpg scan_box=668,1104,950,1216 size=700x278
2026-12-01 17:44:23 UTC  CROP  P14 P14_c02.jpg scan_box=953,1107,1096,1196 size=700x436
2026-12-01 17:44:56 UTC  CROP  P01 P01_c02.jpg scan_box=1025,146,1153,205 size=700x323
2026-12-01 17:45:14 UTC  READINGS  places=7 letters=14 seen_sha256=67ce4912ed181ea04de439b4bcf3a365eb4e3a47573c57b565c450c51c419666
2026-12-01 17:46:23 UTC  APPLY  places=7 changed=1 page_sha256=1cdd608927550b56cb535adfcaf23a259fc9e226703e1ddbf90bd73886962a8a answers_sha256=d42c4b7afe794b81c1555d0197acdec7900d0d0af468be0bd39f01f54e44c757 unknown_commands=0
2026-12-01 17:46:23 UTC  DONE  all conditions hold
2026-12-01 18:08:02 UTC  DONE  all conditions hold
```
