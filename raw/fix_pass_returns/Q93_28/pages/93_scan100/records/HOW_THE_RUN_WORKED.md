# How the run worked: Q93_28_93_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_28_93_100

Page: cote 93, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:31 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=15
2026-12-02 11:41:39 UTC  CROP  P04 P04_c01.jpg scan_box=685,338,1100,414 size=700x128
2026-12-02 11:41:40 UTC  CROP  P04 P04_c02.jpg scan_box=901,393,1153,496 size=700x286
2026-12-02 11:41:40 UTC  CROP  P05 P05_c01.jpg scan_box=257,567,934,640 size=700x75
2026-12-02 11:41:41 UTC  CROP  P07 P07_c01.jpg scan_box=251,656,356,726 size=700x467
2026-12-02 11:41:41 UTC  CROP  P08 P08_c01.jpg scan_box=522,664,624,736 size=700x494
2026-12-02 11:41:41 UTC  CROP  P09 P09_c01.jpg scan_box=379,886,526,932 size=700x219
2026-12-02 11:41:42 UTC  CROP  P10 P10_c01.jpg scan_box=665,877,868,935 size=700x200
2026-12-02 11:41:42 UTC  CROP  P11 P11_c01.jpg scan_box=523,970,590,1050 size=586x700
2026-12-02 11:41:42 UTC  CROP  P12 P12_c01.jpg scan_box=587,985,659,1027 size=700x408
2026-12-02 11:41:43 UTC  CROP  P13 P13_c01.jpg scan_box=518,1046,564,1117 size=454x700
2026-12-02 11:41:43 UTC  CROP  P15 P15_c01.jpg scan_box=607,1150,801,1257 size=700x386
2026-12-02 11:41:43 UTC  CROP  P15 P15_c02.jpg scan_box=1327,1174,1481,1268 size=700x427
2026-12-02 11:41:44 UTC  CROP  X01 X01_c01.jpg scan_box=1075,187,1256,248 size=700x236 on=G02
2026-12-02 11:41:44 UTC  CROP  X02 X02_c01.jpg scan_box=511,462,745,560 size=700x293 on=G02
2026-12-02 11:42:43 UTC  READINGS  places=10 letters=20 seen_sha256=fbd129e5195f611f345aff5900c3e8ee1967902376857785b5ca02170bf0871e
2026-12-02 11:45:45 UTC  APPLY  places=10 changed=5 page_sha256=83451d418e5e843ef34f5540d1ae01fba584d01eff973c45265bd8808cca94ab answers_sha256=40f951a5cf61938064f38ba8aa2f8189067032e88eeb1c1d15f75c47f8d67318 unknown_commands=0
2026-12-02 11:45:45 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:19:22 UTC  DONE  all conditions hold
```
