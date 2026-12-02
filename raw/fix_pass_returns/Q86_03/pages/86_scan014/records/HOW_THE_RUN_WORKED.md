# How the run worked: Q86_03_86_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_03_86_014

Page: cote 86, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:37 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=23
2026-12-02 11:36:49 UTC  CROP  P01 P01_c01.jpg scan_box=451,73,576,143 size=700x392
2026-12-02 11:36:49 UTC  CROP  P03 P03_c01.jpg scan_box=563,300,1072,401 size=700x139
2026-12-02 11:36:50 UTC  CROP  P04 P04_c01.jpg scan_box=890,423,1126,551 size=700x380
2026-12-02 11:36:50 UTC  CROP  P06 P06_c01.jpg scan_box=1212,659,1374,767 size=700x467
2026-12-02 11:36:50 UTC  CROP  P07 P07_c01.jpg scan_box=451,834,646,903 size=700x248
2026-12-02 11:36:50 UTC  CROP  P08 P08_c01.jpg scan_box=714,821,942,905 size=700x258
2026-12-02 11:36:50 UTC  CROP  P10 P10_c01.jpg scan_box=1201,840,1349,965 size=700x591
2026-12-02 11:36:51 UTC  CROP  P11 P11_c01.jpg scan_box=428,1031,646,1096 size=700x209
2026-12-02 11:36:51 UTC  CROP  P12 P12_c01.jpg scan_box=623,1104,983,1211 size=700x208
2026-12-02 11:36:51 UTC  CROP  P13 P13_c01.jpg scan_box=440,1229,556,1348 size=682x700
2026-12-02 11:36:51 UTC  CROP  P14 P14_c01.jpg scan_box=563,1235,688,1352 size=700x655
2026-12-02 11:36:52 UTC  CROP  P16 P16_c01.jpg scan_box=1482,1204,1673,1328 size=700x454
2026-12-02 11:36:52 UTC  CROP  P17 P17_c01.jpg scan_box=761,1312,978,1436 size=700x400
2026-12-02 11:36:52 UTC  CROP  P20 P20_c01.jpg scan_box=261,1441,510,1597 size=700x439
2026-12-02 11:36:52 UTC  CROP  P23 P23_c01.jpg scan_box=592,1996,701,2076 size=700x514
2026-12-02 11:36:52 UTC  CROP  P24 P24_c01.jpg scan_box=1253,2177,1647,2305 size=700x227
2026-12-02 11:38:10 UTC  CROP  P12 P12_c02.jpg scan_box=1183,1100,1654,1219 size=700x177
2026-12-02 11:38:10 UTC  CROP  P12 P12_c03.jpg scan_box=461,1122,639,1202 size=700x315
2026-12-02 11:39:22 UTC  READINGS  places=16 letters=32 seen_sha256=2c80bbd294ab4b9fade04165f161ef4f5d56e7d65abbf257458f2a647437610f
2026-12-02 11:44:04 UTC  APPLY  places=16 changed=3 page_sha256=39dd74daa86c3ee49b6e3fff7946ba60af12c24e99ad75568ecaf7483e7fb1c9 answers_sha256=3ed38841d16f5426ca9a2859bae335fdc1bffecc66dfbf4b68b3c88804511fb8 unknown_commands=0
2026-12-02 11:44:04 UTC  DONE  all conditions hold
2026-12-02 12:19:12 UTC  DONE  all conditions hold
```
