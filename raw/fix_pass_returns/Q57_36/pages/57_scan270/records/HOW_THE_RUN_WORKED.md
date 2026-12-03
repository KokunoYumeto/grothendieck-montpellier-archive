# How the run worked: Q57_36_57_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_36_57_270

Page: cote 57, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 12:11:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:13 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=22
2026-12-03 12:08:08 UTC  CROP  P01 P01_c01.jpg scan_box=246,71,431,134 size=700x238
2026-12-03 12:08:08 UTC  CROP  P04 P04_c01.jpg scan_box=353,165,734,250 size=700x156
2026-12-03 12:08:08 UTC  CROP  P05 P05_c01.jpg scan_box=911,180,1205,278 size=700x233
2026-12-03 12:08:09 UTC  CROP  P06 P06_c01.jpg scan_box=1433,393,1658,501 size=700x336
2026-12-03 12:08:09 UTC  CROP  P07 P07_c01.jpg scan_box=623,484,836,566 size=700x269
2026-12-03 12:08:10 UTC  CROP  P08 P08_c01.jpg scan_box=678,580,777,659 size=700x559
2026-12-03 12:08:10 UTC  CROP  P09 P09_c01.jpg scan_box=944,579,1361,676 size=700x163
2026-12-03 12:08:10 UTC  CROP  P11 P11_c01.jpg scan_box=703,769,814,862 size=700x586
2026-12-03 12:08:11 UTC  CROP  P11 P11_c02.jpg scan_box=1108,758,1543,863 size=700x169
2026-12-03 12:08:11 UTC  CROP  P12 P12_c01.jpg scan_box=1232,898,1408,975 size=700x306
2026-12-03 12:08:11 UTC  CROP  P15 P15_c01.jpg scan_box=1196,996,1317,1078 size=700x474
2026-12-03 12:08:12 UTC  CROP  P17 P17_c01.jpg scan_box=751,1229,963,1331 size=700x337
2026-12-03 12:08:12 UTC  CROP  P18 P18_c01.jpg scan_box=1016,1200,1332,1323 size=700x272
2026-12-03 12:08:13 UTC  CROP  P20 P20_c01.jpg scan_box=768,1416,1144,1515 size=700x184
2026-12-03 12:08:13 UTC  CROP  P20 P20_c02.jpg scan_box=1261,1404,1584,1504 size=700x217
2026-12-03 12:08:13 UTC  CROP  P22 P22_c01.jpg scan_box=464,1638,632,1738 size=700x417
2026-12-03 12:09:24 UTC  READINGS  places=19 letters=37 seen_sha256=8be23e9bba5c516e425649a67644cea485900664dcf32d6119f922e83e9bc826
2026-12-03 12:10:37 UTC  CROP  X01 X01_c01.jpg scan_box=1018,1208,1140,1295 size=700x499 on=G02
2026-12-03 12:11:51 UTC  APPLY  places=19 changed=10 page_sha256=1331a1570f1e7656a34ac53e69a159ad23fb556e9aa629288c8f45840ca8d681 answers_sha256=0345ae3ebcfe0fd133b691223cc557cb2f41520f39aa3d6206dbe1fbbd3acecf unknown_commands=0
2026-12-03 12:11:51 UTC  DONE  all conditions hold
```
