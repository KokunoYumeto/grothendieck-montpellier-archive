# How the run worked: Q11_29_11_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_29_11_007

Page: cote 11, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:51 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 12:45:47 UTC  CROP  P02 P02_c01.jpg scan_box=441,179,704,271 size=700x245
2026-12-02 12:45:47 UTC  CROP  P03 P03_c01.jpg scan_box=690,364,1123,444 size=700x129
2026-12-02 12:45:47 UTC  CROP  P04 P04_c01.jpg scan_box=665,546,885,640 size=700x299
2026-12-02 12:45:47 UTC  CROP  P06 P06_c01.jpg scan_box=1281,649,1516,726 size=700x229
2026-12-02 12:45:47 UTC  CROP  P08 P08_c01.jpg scan_box=291,878,638,955 size=700x155
2026-12-02 12:45:48 UTC  CROP  P10 P10_c01.jpg scan_box=66,1110,419,1368 size=700x512
2026-12-02 12:45:48 UTC  CROP  P11 P11_c01.jpg scan_box=851,1112,1161,1196 size=700x190
2026-12-02 12:45:48 UTC  CROP  P12 P12_c01.jpg scan_box=158,1377,471,1642 size=700x593
2026-12-02 12:45:48 UTC  CROP  P13 P13_c01.jpg scan_box=721,1218,1229,1341 size=700x169
2026-12-02 12:45:48 UTC  CROP  P13 P13_c02.jpg scan_box=1379,1229,1696,1321 size=700x203
2026-12-02 12:45:49 UTC  CROP  P15 P15_c01.jpg scan_box=1058,1634,1299,1718 size=700x244
2026-12-02 12:45:49 UTC  CROP  P17 P17_c01.jpg scan_box=1030,1695,1245,1807 size=700x365 on=G05
2026-12-02 12:45:49 UTC  CROP  P18 P18_c01.jpg scan_box=1212,1716,1339,1811 size=700x524 on=G05
2026-12-02 12:45:49 UTC  CROP  P22 P22_c01.jpg scan_box=1030,2045,1281,2121 size=700x212
2026-12-02 12:45:49 UTC  CROP  P23 P23_c01.jpg scan_box=326,2124,506,2183 size=700x229
2026-12-02 12:45:50 UTC  CROP  P26 P26_c01.jpg scan_box=422,1279,725,1566 size=700x663 on=G04
2026-12-02 12:45:50 UTC  CROP  P19 P19_c01.jpg scan_box=1351,1707,1609,1761 size=700x147 on=G05
2026-12-02 12:46:58 UTC  CROP  P13 P13_c03.jpg scan_box=754,1420,1153,1521 size=700x177
2026-12-02 12:46:58 UTC  CROP  P17 P17_c02.jpg scan_box=456,1750,652,1817 size=700x239 on=G05
2026-12-02 12:46:58 UTC  CROP  P26 P26_c02.jpg scan_box=474,1328,608,1408 size=700x418 on=G04
2026-12-02 12:46:59 UTC  CROP  P11 P11_c02.jpg scan_box=676,1131,879,1224 size=700x321
2026-12-02 12:47:30 UTC  READINGS  places=17 letters=31 seen_sha256=a1c20e8c870f9c9fa30d46798dea104f5bfe7e4b6745f2a3348f58bfa79fc2e2
2026-12-02 12:48:49 UTC  CROP  P02 P02_c02.jpg scan_box=1379,1806,1493,1898 size=700x565 on=G05
2026-12-02 12:50:16 UTC  APPLY  places=17 changed=13 page_sha256=3909486607a66ed5dea094b6cfebdf1f595cf857e7a3bda80405c284c29f6013 answers_sha256=5c4bdaa17704175c3b2c57a0abd7af8f2e13bcfe9ac400be83a9b0ccf1f24375 unknown_commands=0
2026-12-02 12:50:16 UTC  DONE  all conditions hold
2026-12-02 13:16:26 UTC  DONE  all conditions hold
```
