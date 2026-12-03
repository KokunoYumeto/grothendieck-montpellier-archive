# How the run worked: Q157x5a_14_157-5_596

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_14_157-5_596

Page: cote 157-5, scan 596. Written by tools/done.py from out/progress.log, 2026-12-03 20:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:46 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-03 20:14:01 UTC  CROP  P02 P02_c01.jpg scan_box=412,187,559,267 size=700x381
2026-12-03 20:14:01 UTC  CROP  P03 P03_c01.jpg scan_box=1298,134,1431,213 size=700x416
2026-12-03 20:14:01 UTC  CROP  P04 P04_c01.jpg scan_box=263,387,561,470 size=700x195
2026-12-03 20:14:01 UTC  CROP  P05 P05_c01.jpg scan_box=1065,299,1310,399 size=700x286
2026-12-03 20:14:01 UTC  CROP  P06 P06_c01.jpg scan_box=498,553,1152,684 size=700x140
2026-12-03 20:14:01 UTC  CROP  P06 P06_c02.jpg scan_box=874,656,1352,781 size=700x183
2026-12-03 20:14:01 UTC  CROP  P06 P06_c03.jpg scan_box=1339,590,1578,769 size=700x524
2026-12-03 20:14:01 UTC  CROP  P07 P07_c01.jpg scan_box=353,1050,886,1203 size=700x201
2026-12-03 20:14:02 UTC  CROP  P10 P10_c01.jpg scan_box=612,1327,1133,1490 size=700x219
2026-12-03 20:14:02 UTC  CROP  P11 P11_c01.jpg scan_box=1446,1374,1639,1490 size=700x421
2026-12-03 20:14:02 UTC  CROP  P12 P12_c01.jpg scan_box=537,1576,1108,1782 size=700x253
2026-12-03 20:14:02 UTC  CROP  P12 P12_c02.jpg scan_box=1096,1501,1659,1727 size=700x281
2026-12-03 20:14:02 UTC  CROP  P15 P15_c01.jpg scan_box=832,1855,1430,2025 size=700x199
2026-12-03 20:14:02 UTC  CROP  P16 P16_c01.jpg scan_box=773,2016,1111,2146 size=700x269
2026-12-03 20:14:02 UTC  CROP  P17 P17_c01.jpg scan_box=0,1057,447,1589 size=588x700 on=page.jpg
2026-12-03 20:14:02 UTC  CROP  P18 P18_c01.jpg scan_box=0,1636,519,2131 size=700x668 on=page.jpg
2026-12-03 20:14:02 UTC  CROP  P19 P19_c01.jpg scan_box=1085,1033,1652,1557 size=700x647 on=page.jpg
2026-12-03 20:14:02 UTC  CROP  P20 P20_c01.jpg scan_box=1233,1301,1664,1764 size=652x700 on=page.jpg
2026-12-03 20:14:03 UTC  CROP  P19 P19_c02.jpg scan_box=1528,562,1668,934 size=263x700 on=page.jpg
2026-12-03 20:14:03 UTC  CROP  P17 P17_c02.jpg scan_box=0,1377,271,1752 size=506x700 on=page.jpg
2026-12-03 20:15:39 UTC  CROP-REFUSED  P20 used=20 cap=20
2026-12-03 20:15:55 UTC  READINGS  places=15 letters=15 seen_sha256=4345e2ca51105011d0387a6465943d01b8c84db0a99925bab930ec56b3c2fd65
2026-12-03 20:16:43 UTC  APPLY  places=15 changed=11 page_sha256=55e2033e1d4e8a4d84583653ae9312d09f34e39ba2681967089bcb2c4738d071 answers_sha256=1b7258374978e7a59edc1568ceee1e453af93c92ef5f09a41f0da7e5d67dd031 unknown_commands=0
2026-12-03 20:16:43 UTC  DONE  all conditions hold
2026-12-03 20:22:32 UTC  DONE  all conditions hold
```
