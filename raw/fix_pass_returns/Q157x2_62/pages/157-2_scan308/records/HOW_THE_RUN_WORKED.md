# How the run worked: Q157x2_62_157-2_308

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_62_157-2_308

Page: cote 157-2, scan 308. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:39 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=27
2026-12-03 15:53:15 UTC  CROP  P09 P09_c01.jpg scan_box=884,699,1062,760 size=700x240
2026-12-03 15:53:15 UTC  CROP  P12 P12_c01.jpg scan_box=1377,875,1659,963 size=700x218
2026-12-03 15:53:15 UTC  CROP  P14 P14_c01.jpg scan_box=1197,1030,1295,1092 size=700x443
2026-12-03 15:53:15 UTC  CROP  P15 P15_c01.jpg scan_box=1334,1012,1446,1083 size=700x444
2026-12-03 15:53:16 UTC  CROP  P17 P17_c01.jpg scan_box=846,1217,1059,1297 size=700x263
2026-12-03 15:53:16 UTC  CROP  P17 P17_c02.jpg scan_box=1079,1203,1193,1275 size=700x442
2026-12-03 15:53:16 UTC  CROP  P19 P19_c01.jpg scan_box=475,1332,765,1436 size=700x251
2026-12-03 15:53:16 UTC  CROP  P27 P27_c01.jpg scan_box=1472,2074,1588,2159 size=700x513
2026-12-03 15:54:46 UTC  READINGS  places=7 letters=7 seen_sha256=94c91e1bdb0914ae87b768519cab6d8ccd2f361bf1241e5086a16968874f984c
2026-12-03 15:55:50 UTC  CROP  P09 P09_c02.jpg scan_box=627,643,828,722 size=700x275
2026-12-03 15:55:50 UTC  CROP  P12 P12_c02.jpg scan_box=847,948,1309,1030 size=700x124
2026-12-03 15:57:18 UTC  APPLY  places=7 changed=5 page_sha256=f3eb2465eb3581cf513caf354f65935adc2f3a0d4b7fcdf60485425737090c0d answers_sha256=1cc7e58f438c1fa46f8bf117e51cb72eb80d2b5ec0c231b18dadafd1e86d8c33 unknown_commands=0
2026-12-03 15:57:18 UTC  DONE  all conditions hold
```
