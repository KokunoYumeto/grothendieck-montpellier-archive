# How the run worked: Q62_11_62_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_11_62_013

Page: cote 62, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:49 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 11:42:06 UTC  CROP  P02 P02_c01.jpg scan_box=526,166,921,243 size=700x136
2026-12-02 11:42:06 UTC  CROP  P03 P03_c01.jpg scan_box=1372,187,1489,241 size=700x323
2026-12-02 11:42:06 UTC  CROP  P04 P04_c01.jpg scan_box=615,323,1097,369 size=700x67
2026-12-02 11:42:06 UTC  CROP  P05 P05_c01.jpg scan_box=736,357,870,429 size=700x376
2026-12-02 11:42:07 UTC  CROP  P06 P06_c01.jpg scan_box=947,420,1495,535 size=700x147
2026-12-02 11:42:07 UTC  CROP  P09 P09_c01.jpg scan_box=598,650,805,730 size=700x271
2026-12-02 11:42:07 UTC  CROP  P11 P11_c01.jpg scan_box=518,749,629,802 size=700x334
2026-12-02 11:42:07 UTC  CROP  P14 P14_c01.jpg scan_box=355,1214,596,1334 size=700x349
2026-12-02 11:42:08 UTC  CROP  P15 P15_c01.jpg scan_box=817,1451,929,1514 size=700x394
2026-12-02 11:42:08 UTC  CROP  P16 P16_c01.jpg scan_box=1044,1429,1615,1514 size=700x104
2026-12-02 11:42:08 UTC  CROP  P17 P17_c01.jpg scan_box=980,1772,1141,1842 size=700x304
2026-12-02 11:42:08 UTC  CROP  P18 P18_c01.jpg scan_box=410,1858,787,1944 size=700x160
2026-12-02 11:42:09 UTC  CROP  P18 P18_c02.jpg scan_box=792,1852,1045,1934 size=700x227
2026-12-02 11:42:09 UTC  CROP  X01 X01_c01.jpg scan_box=1235,1754,1528,1841 size=700x208 on=G05
2026-12-02 11:43:27 UTC  READINGS  places=13 letters=26 seen_sha256=c97b14f0c0adc17f1ff458e2149aff31777d7732b948502b90668500e38a8080
2026-12-02 11:45:25 UTC  APPLY  places=13 changed=7 page_sha256=c0a6f416accea6866ba6355e1ac640f1c79490d3f17e8a5f2c458d6d94753a3f answers_sha256=481a946c654bb5172879db0e53dded5c8a514ee8ea5a2b559756cd512e3bd39f unknown_commands=0
2026-12-02 11:45:25 UTC  DONE  all conditions hold
2026-12-02 12:21:31 UTC  DONE  all conditions hold
```
