# How the run worked: Q161x4_03_161-4_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_03_161-4_015

Page: cote 161-4, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:20 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=31
2026-12-02 09:14:25 UTC  CROP  P01 P01_c01.jpg scan_box=214,40,399,108 size=700x257
2026-12-02 09:14:25 UTC  CROP  P03 P03_c01.jpg scan_box=302,109,652,234 size=700x250
2026-12-02 09:14:25 UTC  CROP  P03 P03_c02.jpg scan_box=638,123,1087,254 size=700x204
2026-12-02 09:14:25 UTC  CROP  P05 P05_c01.jpg scan_box=417,251,806,311 size=700x108
2026-12-02 09:14:25 UTC  CROP  P06 P06_c01.jpg scan_box=856,290,1054,367 size=700x272
2026-12-02 09:14:26 UTC  CROP  P07 P07_c01.jpg scan_box=1104,305,1340,380 size=700x222
2026-12-02 09:14:26 UTC  CROP  P07 P07_c02.jpg scan_box=1294,302,1480,446 size=700x542
2026-12-02 09:14:26 UTC  CROP  P09 P09_c01.jpg scan_box=1280,444,1503,521 size=700x242
2026-12-02 09:14:26 UTC  CROP  P14 P14_c01.jpg scan_box=728,687,1123,763 size=700x135
2026-12-02 09:14:26 UTC  CROP  P15 P15_c01.jpg scan_box=542,787,817,863 size=700x193
2026-12-02 09:14:26 UTC  CROP  P15 P15_c02.jpg scan_box=830,775,1158,850 size=700x160
2026-12-02 09:14:26 UTC  CROP  P16 P16_c01.jpg scan_box=441,923,686,975 size=700x149
2026-12-02 09:14:27 UTC  CROP  P18 P18_c01.jpg scan_box=984,920,1636,979 size=700x63
2026-12-02 09:14:27 UTC  CROP  P19 P19_c01.jpg scan_box=694,985,998,1063 size=700x180
2026-12-02 09:14:27 UTC  CROP  P23 P23_c01.jpg scan_box=1488,1130,1700,1217 size=700x287
2026-12-02 09:14:27 UTC  CROP  P26 P26_c01.jpg scan_box=141,1417,833,1687 size=700x273
2026-12-02 09:14:27 UTC  CROP  P26 P26_c02.jpg scan_box=539,1558,982,1841 size=700x447
2026-12-02 09:14:27 UTC  CROP  P26 P26_c03.jpg scan_box=868,1589,1476,1846 size=700x296
2026-12-02 09:14:28 UTC  CROP  P27 P27_c01.jpg scan_box=197,2112,412,2195 size=700x270
2026-12-02 09:14:28 UTC  CROP  P29 P29_c01.jpg scan_box=201,2180,357,2233 size=700x238
2026-12-02 09:14:28 UTC  CROP  P30 P30_c01.jpg scan_box=482,2337,1134,2442 size=700x113
2026-12-02 09:14:28 UTC  CROP  P30 P30_c02.jpg scan_box=452,2398,1000,2586 size=700x240
2026-12-02 09:14:28 UTC  CROP  P31 P31_c01.jpg scan_box=853,2679,1344,2754 size=700x107
2026-12-02 09:14:28 UTC  CROP  P31 P31_c02.jpg scan_box=317,2609,969,2673 size=700x69
2026-12-02 09:16:06 UTC  CROP  P14 P14_c02.jpg scan_box=755,708,822,769 size=700x637
2026-12-02 09:16:06 UTC  CROP  P26 P26_c04.jpg scan_box=331,1683,810,2023 size=700x497
2026-12-02 09:16:06 UTC  CROP  P03 P03_c03.jpg scan_box=957,135,1049,199 size=700x487
2026-12-02 09:17:00 UTC  READINGS  places=21 letters=41 seen_sha256=b136f50523a73bcae12f25130d8ac5ab78ed0f2ae4c18ea29f8049d5370e12f7
2026-12-02 09:19:29 UTC  CROP  P12 P12_c01.jpg scan_box=1017,582,1194,633 size=700x202
2026-12-02 09:21:06 UTC  APPLY  places=21 changed=11 page_sha256=743ac4f33df822a607726636ae18f717a9fb419310d7f19a4c157bba150cd2c9 answers_sha256=f652608e79d3c931b1e8a2d2426156ab61e99ca9527a99ee5158e7fa0f575975 unknown_commands=0
2026-12-02 09:21:06 UTC  DONE  all conditions hold
2026-12-02 09:41:57 UTC  APPLY  places=21 changed=11 page_sha256=b5fb7380c18e5e6ae302862beca0342049e218178c87127d614ea329132dd3cd answers_sha256=ba8a30997d14761bc36be02e8c98e22852903d20f876eab7ae60f9eccc175441 unknown_commands=0
2026-12-02 09:41:58 UTC  DONE  all conditions hold
2026-12-02 09:44:13 UTC  DONE  all conditions hold
```
