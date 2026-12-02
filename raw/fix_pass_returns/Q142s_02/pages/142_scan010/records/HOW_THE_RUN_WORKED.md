# How the run worked: Q142s_02_142_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_02_142_010

Page: cote 142, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:27 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 15:42:23 UTC  CROP  P01 P01_c01.jpg scan_box=316,174,433,284 size=700x658
2026-12-02 15:42:23 UTC  CROP  P03 P03_c01.jpg scan_box=1104,333,1647,428 size=700x122
2026-12-02 15:42:24 UTC  CROP  P04 P04_c01.jpg scan_box=301,618,1105,785 size=700x145
2026-12-02 15:42:24 UTC  CROP  P05 P05_c01.jpg scan_box=630,682,943,772 size=700x201
2026-12-02 15:42:24 UTC  CROP  P08 P08_c01.jpg scan_box=1413,1000,1582,1085 size=700x352
2026-12-02 15:42:24 UTC  CROP  P09 P09_c01.jpg scan_box=709,1106,1026,1231 size=700x276
2026-12-02 15:42:24 UTC  CROP  P10 P10_c01.jpg scan_box=953,1244,1111,1336 size=700x408
2026-12-02 15:42:24 UTC  CROP  P11 P11_c01.jpg scan_box=739,1484,913,1611 size=700x511
2026-12-02 15:42:25 UTC  CROP  P12 P12_c01.jpg scan_box=369,1786,534,1871 size=700x361
2026-12-02 15:42:25 UTC  CROP  P13 P13_c01.jpg scan_box=1020,1833,1134,1882 size=700x301 on=G04
2026-12-02 15:42:25 UTC  CROP  P14 P14_c01.jpg scan_box=586,2023,853,2103 size=700x210 on=G04
2026-12-02 15:42:25 UTC  CROP  P15 P15_c01.jpg scan_box=971,1982,1233,2052 size=700x187 on=G04
2026-12-02 15:42:25 UTC  CROP  P17 P17_c01.jpg scan_box=513,2273,984,2342 size=700x103
2026-12-02 15:42:25 UTC  CROP  P17 P17_c02.jpg scan_box=528,2181,1246,2293 size=700x109
2026-12-02 15:42:25 UTC  CROP  P18 P18_c01.jpg scan_box=19,2244,128,2344 size=700x642 on=page.jpg
2026-12-02 15:43:05 UTC  CROP  P17 P17_c03.jpg scan_box=583,2286,652,2341 size=700x558
2026-12-02 15:43:05 UTC  CROP  P17 P17_c04.jpg scan_box=888,2260,1128,2319 size=700x172
2026-12-02 15:44:38 UTC  READINGS  places=14 letters=16 seen_sha256=116496864b5ec16d86119fb53ca9531492d4be35d0744a2a702f41fc4391a4d6
2026-12-02 15:46:26 UTC  CROP  P09 P09_c02.jpg scan_box=833,1096,1600,1263 size=700x152
2026-12-02 15:46:27 UTC  CROP  X01 X01_c01.jpg scan_box=1268,455,1493,582 size=700x395 on=G02
2026-12-02 15:48:19 UTC  APPLY  places=14 changed=12 page_sha256=53036386bcb75f3c7f2bd48ed04df5197a1ba99c884167c634e5b6ef0dd42987 answers_sha256=2de7cc041c4c704b50e81ebab8b2891278664f2870a76398d1f322ca0fcc36b7 unknown_commands=0
2026-12-02 15:48:19 UTC  DONE  all conditions hold
```
