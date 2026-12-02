# How the run worked: Q31_09_31_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_09_31_101

Page: cote 31, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:53 UTC.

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
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:06 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-02 12:38:59 UTC  CROP  P01 P01_c01.jpg scan_box=471,497,1089,597 size=700x113
2026-12-02 12:38:59 UTC  CROP  P02 P02_c01.jpg scan_box=988,547,1601,700 size=700x175 on=page.jpg
2026-12-02 12:38:59 UTC  CROP  P03 P03_c01.jpg scan_box=1133,680,1250,802 size=671x700
2026-12-02 12:38:59 UTC  CROP  P04 P04_c01.jpg scan_box=1246,716,1569,816 size=700x217
2026-12-02 12:39:00 UTC  CROP  P05 P05_c01.jpg scan_box=1083,886,1284,959 size=700x254
2026-12-02 12:39:00 UTC  CROP  P06 P06_c01.jpg scan_box=475,1020,773,1140 size=700x282
2026-12-02 12:39:00 UTC  CROP  P06 P06_c02.jpg scan_box=939,1014,1167,1159 size=700x445
2026-12-02 12:39:00 UTC  CROP  P06 P06_c03.jpg scan_box=1155,1021,1525,1129 size=700x204
2026-12-02 12:39:01 UTC  CROP  P07 P07_c01.jpg scan_box=613,1182,918,1256 size=700x170
2026-12-02 12:39:01 UTC  CROP  P08 P08_c01.jpg scan_box=1119,1271,1275,1390 size=700x534
2026-12-02 12:39:01 UTC  CROP  P08 P08_c02.jpg scan_box=1328,1275,1582,1371 size=700x265
2026-12-02 12:39:01 UTC  CROP  P09 P09_c01.jpg scan_box=779,1470,1412,1614 size=700x159
2026-12-02 12:39:02 UTC  CROP  P10 P10_c01.jpg scan_box=490,1984,722,2077 size=700x281
2026-12-02 12:39:02 UTC  CROP  P11 P11_c01.jpg scan_box=1190,2030,1600,2098 size=700x116
2026-12-02 12:39:31 UTC  READINGS  places=11 letters=22 seen_sha256=9399c9df3c3ba82ea2d9362de8d699dbe63aa409dcdd5f25e2959a3f8bf94671
2026-12-02 12:41:10 UTC  APPLY  places=11 changed=7 page_sha256=83209069b8bef3cd83be118068d21a16fecd63a055399c0eec35b81f0c5b03b6 answers_sha256=1da13b23d8fa78e33eb70e714bc15b03ba3eed3dc0618eea62d784418449143a unknown_commands=0
2026-12-02 12:41:10 UTC  DONE  all conditions hold
2026-12-02 12:55:53 UTC  DONE  all conditions hold
```
