# How the run worked: Q14_11_14_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_11_14_037

Page: cote 14, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:39:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:59 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-02 12:31:35 UTC  CROP  P03 P03_c01.jpg scan_box=960,255,1130,354 size=700x408
2026-12-02 12:31:36 UTC  CROP  P04 P04_c01.jpg scan_box=1241,208,1534,337 size=700x308
2026-12-02 12:31:36 UTC  CROP  P05 P05_c01.jpg scan_box=233,401,481,492 size=700x257
2026-12-02 12:31:36 UTC  CROP  P07 P07_c01.jpg scan_box=1179,454,1446,555 size=700x265
2026-12-02 12:31:36 UTC  CROP  P09 P09_c01.jpg scan_box=1242,688,1399,773 size=700x379
2026-12-02 12:31:36 UTC  CROP  P13 P13_c01.jpg scan_box=1193,962,1418,1074 size=700x348
2026-12-02 12:31:36 UTC  CROP  P13 P13_c02.jpg scan_box=1416,972,1667,1176 size=700x569
2026-12-02 12:31:36 UTC  CROP  P15 P15_c01.jpg scan_box=218,1279,531,1358 size=700x177
2026-12-02 12:31:37 UTC  CROP  P18 P18_c01.jpg scan_box=860,1608,1039,1683 size=700x293
2026-12-02 12:31:37 UTC  CROP  P19 P19_c01.jpg scan_box=1277,1573,1421,1648 size=700x365
2026-12-02 12:31:37 UTC  CROP  P19 P19_c02.jpg scan_box=1483,1571,1646,1665 size=700x404
2026-12-02 12:31:37 UTC  CROP  P12 P12_c01.jpg scan_box=396,1036,494,1116 size=700x571
2026-12-02 12:31:37 UTC  CROP  X01 X01_c01.jpg scan_box=1287,875,1465,965 size=700x354 on=G03
2026-12-02 12:32:58 UTC  CROP  X02 X02_c01.jpg scan_box=729,709,827,794 size=700x607 on=G02
2026-12-02 12:33:23 UTC  READINGS  places=11 letters=21 seen_sha256=86e8fe11a05562a507fe8a61b6661ba3de7cf513e2dbc2f0ac0962bc82f3af92
2026-12-02 12:35:33 UTC  APPLY  places=11 changed=5 page_sha256=a2822eef09a18d6fe3bccb43941827afdabbd482863e55d69afe6a1cf6a11513 answers_sha256=36da402a2dba3f287427bdea14b8a77f562af265a28941aab10a118219819e5e unknown_commands=0
2026-12-02 12:35:33 UTC  DONE  all conditions hold
2026-12-02 12:38:34 UTC  DONE  all conditions hold
2026-12-02 12:39:43 UTC  DONE  all conditions hold
```
