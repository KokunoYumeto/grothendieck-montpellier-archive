# How the run worked: Q14_04_14_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_04_14_065

Page: cote 14, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:09 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 12:08:02 UTC  CROP  P01 P01_c01.jpg scan_box=336,17,884,86 size=700x88
2026-12-02 12:08:03 UTC  CROP  P02 P02_c01.jpg scan_box=1288,87,1403,157 size=700x426
2026-12-02 12:08:03 UTC  CROP  P03 P03_c01.jpg scan_box=476,249,817,343 size=700x193
2026-12-02 12:08:03 UTC  CROP  P03 P03_c02.jpg scan_box=1319,264,1622,401 size=700x317
2026-12-02 12:08:03 UTC  CROP  P05 P05_c01.jpg scan_box=1202,344,1648,433 size=700x140
2026-12-02 12:08:03 UTC  CROP  P08 P08_c01.jpg scan_box=274,887,456,978 size=700x350
2026-12-02 12:08:03 UTC  CROP  P09 P09_c01.jpg scan_box=675,856,879,990 size=700x460
2026-12-02 12:08:04 UTC  CROP  P10 P10_c01.jpg scan_box=950,815,1561,950 size=700x155
2026-12-02 12:08:04 UTC  CROP  P11 P11_c01.jpg scan_box=950,929,1649,1026 size=700x97 on=G02
2026-12-02 12:08:04 UTC  CROP  P12 P12_c01.jpg scan_box=929,1112,1045,1184 size=700x434
2026-12-02 12:08:04 UTC  CROP  P13 P13_c01.jpg scan_box=277,1185,671,1299 size=700x203
2026-12-02 12:08:04 UTC  CROP  P14 P14_c01.jpg scan_box=592,1254,859,1346 size=700x241
2026-12-02 12:08:04 UTC  CROP  P14 P14_c02.jpg scan_box=994,1250,1462,1340 size=700x135
2026-12-02 12:08:05 UTC  CROP  P15 P15_c01.jpg scan_box=269,1455,372,1549 size=700x639
2026-12-02 12:08:05 UTC  CROP  P16 P16_c01.jpg scan_box=425,1548,812,1637 size=700x161
2026-12-02 12:08:05 UTC  CROP  P16 P16_c02.jpg scan_box=898,1519,1247,1637 size=700x237
2026-12-02 12:08:05 UTC  CROP  P18 P18_c01.jpg scan_box=262,1689,431,1754 size=700x269
2026-12-02 12:08:05 UTC  CROP  P19 P19_c01.jpg scan_box=1217,1623,1574,1713 size=700x176
2026-12-02 12:08:06 UTC  CROP  P21 P21_c01.jpg scan_box=13,793,373,1051 size=700x502 on=G02
2026-12-02 12:08:06 UTC  CROP  P21 P21_c02.jpg scan_box=8,997,367,1190 size=700x376 on=G02
2026-12-02 12:10:09 UTC  CROP  P11 P11_c02.jpg scan_box=950,943,1182,1018 size=700x226 on=G02
2026-12-02 12:11:38 UTC  READINGS  places=16 letters=31 seen_sha256=453029e104c4cf834cc0078a52670c74b98c149b1a0d6325a0307a6db8dce287
2026-12-02 12:17:15 UTC  APPLY  places=16 changed=7 page_sha256=afc052b6703afa20066b0659dab054d8573199e2b74852450df63181481e3180 answers_sha256=2acc4bc061bc4317c39bdb81c052146f03c0603185d3d8a2c8f5785d1f1ba495 unknown_commands=0
2026-12-02 12:17:16 UTC  DONE  all conditions hold
2026-12-02 12:19:08 UTC  DONE  all conditions hold
```
