# How the run worked: N34_04_34_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_058

Page: cote 34, scan 58. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:46 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=14
2026-12-01 17:50:33 UTC  CROP  P10 P10_c01.jpg scan_box=17,979,204,1122 size=700x535
2026-12-01 17:50:33 UTC  CROP  P23 P23_c01.jpg scan_box=905,1392,1210,1454 size=700x142
2026-12-01 17:50:34 UTC  CROP  P24 P24_c01.jpg scan_box=870,1388,1608,1527 size=700x132
2026-12-01 17:50:34 UTC  CROP  P31 P31_c01.jpg scan_box=1355,1574,1638,1657 size=700x205
2026-12-01 17:50:34 UTC  CROP  P32 P32_c01.jpg scan_box=517,1717,700,1792 size=700x287
2026-12-01 17:50:35 UTC  CROP  P35 P35_c01.jpg scan_box=333,1984,1453,2070 size=700x54
2026-12-01 17:50:35 UTC  CROP  P37 P37_c01.jpg scan_box=11,83,334,463 size=595x700 on=page.jpg
2026-12-01 17:50:35 UTC  CROP  P37 P37_c02.jpg scan_box=11,410,342,767 size=649x700 on=page.jpg
2026-12-01 17:51:34 UTC  READINGS  places=7 letters=14 seen_sha256=4a29593300ea9a44acf3a39917d16406e119fa0b213ac0c277ba785c767b0fae
2026-12-01 17:52:53 UTC  CROP  P23 P23_c02.jpg scan_box=914,1394,1104,1451 size=700x210
2026-12-01 17:54:57 UTC  APPLY  places=7 changed=4 page_sha256=165f8ee1261cf298bb2c2f1cb4064530c3eef8e2ac07bd02fd2af8c50e8b6ad7 answers_sha256=da4031e44aa216e301f86d33dbd8c322dadde2b545e1996a36da8f204dfec4e1 unknown_commands=0
2026-12-01 17:54:57 UTC  DONE  all conditions hold
2026-12-01 18:05:40 UTC  DONE  all conditions hold
```
