# How the run worked: P84_07_84_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_07_84_035

Page: cote 84, scan 35. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:30 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=28
2026-12-01 18:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=435,138,773,250 size=700x232
2026-12-01 18:39:16 UTC  CROP  P03 P03_c01.jpg scan_box=1119,260,1211,334 size=700x563
2026-12-01 18:39:17 UTC  CROP  P06 P06_c01.jpg scan_box=579,564,753,637 size=700x294
2026-12-01 18:39:18 UTC  CROP  P06 P06_c02.jpg scan_box=609,634,762,704 size=700x320
2026-12-01 18:39:18 UTC  CROP  P07 P07_c01.jpg scan_box=200,729,419,850 size=700x387 on=G03
2026-12-01 18:39:19 UTC  CROP  P09 P09_c01.jpg scan_box=876,850,996,933 size=700x484
2026-12-01 18:39:20 UTC  CROP  P11 P11_c01.jpg scan_box=206,952,346,1029 size=700x385
2026-12-01 18:39:20 UTC  CROP  P12 P12_c01.jpg scan_box=204,1028,593,1138 size=700x198
2026-12-01 18:39:20 UTC  CROP  P13 P13_c01.jpg scan_box=1311,1082,1511,1186 size=700x364
2026-12-01 18:39:21 UTC  CROP  P13 P13_c02.jpg scan_box=657,1186,930,1267 size=700x208
2026-12-01 18:39:21 UTC  CROP  P15 P15_c01.jpg scan_box=1004,1257,1196,1386 size=700x470
2026-12-01 18:39:21 UTC  CROP  P16 P16_c01.jpg scan_box=428,1411,535,1504 size=700x608
2026-12-01 18:39:22 UTC  CROP  P18 P18_c01.jpg scan_box=924,1459,1354,1550 size=700x148
2026-12-01 18:39:22 UTC  CROP  P18 P18_c02.jpg scan_box=462,1494,733,1605 size=700x287
2026-12-01 18:39:23 UTC  CROP  P19 P19_c01.jpg scan_box=260,1921,832,2018 size=700x119
2026-12-01 18:39:23 UTC  CROP  P24 P24_c01.jpg scan_box=639,2086,769,2176 size=700x485
2026-12-01 18:39:24 UTC  CROP  P28 P28_c01.jpg scan_box=213,2281,538,2342 size=700x131
2026-12-01 18:39:24 UTC  CROP  P29 P29_c01.jpg scan_box=19,503,635,1116 size=700x697
2026-12-01 18:39:24 UTC  CROP  P29 P29_c02.jpg scan_box=15,887,475,1519 size=509x700
2026-12-01 18:41:06 UTC  READINGS  places=15 letters=30 seen_sha256=a84bad94de7dd2d5e36ee5fb5c4248141c8872088a3d02a6750daf7d3992d97a
2026-12-01 18:42:37 UTC  CROP  P16 P16_c02.jpg scan_box=531,2000,620,2082 size=700x645 on=G07
2026-12-01 18:44:05 UTC  APPLY  places=15 changed=5 page_sha256=baff6a040eaeb61d1528cbb62a3def88f463df0f81a657bbbfdbe56aa7cf4cbc answers_sha256=650b3fc8047be39741e25fa47f0097001807d7edecbe1448674b24a911fda894 unknown_commands=0
2026-12-01 18:44:05 UTC  DONE  all conditions hold
```
