# How the run worked: P78_07_78_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_07_78_036

Page: cote 78, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:53 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 08:08:50 UTC  CROP  P02 P02_c01.jpg scan_box=1076,295,1197,361 size=700x382
2026-12-02 08:08:50 UTC  CROP  P03 P03_c01.jpg scan_box=1364,266,1491,353 size=700x480
2026-12-02 08:08:50 UTC  CROP  P04 P04_c01.jpg scan_box=1550,304,1657,356 size=700x340
2026-12-02 08:08:50 UTC  CROP  P05 P05_c01.jpg scan_box=660,341,768,406 size=700x421
2026-12-02 08:08:50 UTC  CROP  P05 P05_c02.jpg scan_box=884,340,980,393 size=700x386
2026-12-02 08:08:51 UTC  CROP  P06 P06_c01.jpg scan_box=252,389,351,449 size=700x424
2026-12-02 08:08:51 UTC  CROP  P07 P07_c01.jpg scan_box=344,593,515,715 size=700x499
2026-12-02 08:08:51 UTC  CROP  P08 P08_c01.jpg scan_box=996,737,1106,832 size=700x605
2026-12-02 08:08:51 UTC  CROP  P09 P09_c01.jpg scan_box=522,1000,1069,1144 size=700x184
2026-12-02 08:08:51 UTC  CROP  P10 P10_c01.jpg scan_box=1353,1014,1473,1122 size=700x630
2026-12-02 08:08:51 UTC  CROP  P11 P11_c01.jpg scan_box=1016,1147,1131,1218 size=700x432
2026-12-02 08:08:51 UTC  CROP  P12 P12_c01.jpg scan_box=344,1288,492,1363 size=700x355
2026-12-02 08:08:52 UTC  CROP  P12 P12_c02.jpg scan_box=628,1251,855,1344 size=700x287
2026-12-02 08:08:52 UTC  CROP  P12 P12_c03.jpg scan_box=1114,1242,1268,1321 size=700x359
2026-12-02 08:08:52 UTC  CROP  P13 P13_c01.jpg scan_box=1159,1346,1559,1450 size=700x182
2026-12-02 08:08:52 UTC  CROP  P14 P14_c01.jpg scan_box=842,1508,1069,1608 size=700x308
2026-12-02 08:08:52 UTC  CROP  P15 P15_c01.jpg scan_box=1317,1684,1627,1832 size=700x334
2026-12-02 08:08:52 UTC  CROP  P17 P17_c01.jpg scan_box=661,2128,781,2227 size=700x578
2026-12-02 08:08:53 UTC  CROP  P18 P18_c01.jpg scan_box=1457,2085,1547,2154 size=700x537
2026-12-02 08:08:53 UTC  CROP  P19 P19_c01.jpg scan_box=385,2225,474,2308 size=700x653 on=G05
2026-12-02 08:08:53 UTC  CROP  P20 P20_c01.jpg scan_box=531,2235,614,2293 size=700x489 on=G05
2026-12-02 08:08:53 UTC  CROP  P21 P21_c01.jpg scan_box=746,2211,881,2297 size=700x446 on=G05
2026-12-02 08:08:53 UTC  CROP  P22 P22_c01.jpg scan_box=1119,2153,1304,2231 size=700x295
2026-12-02 08:10:22 UTC  READINGS  places=20 letters=40 seen_sha256=78a5cd39f9787ca5dce2fae01ea8c7c190e06fccd0cbe210cd24316a5c34f270
2026-12-02 08:12:41 UTC  APPLY  places=20 changed=9 page_sha256=5efd1810f96ae664ca13d348a263dacd86021fcf76280688756c88af0fa984b4 answers_sha256=ffefd8da691736f9e6b76fd3d8311f05ca410c4b3dc9de169114ca282ea13b9b unknown_commands=0
2026-12-02 08:12:41 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:19:44 UTC  CROP  X01 X01_c01.jpg scan_box=614,1431,711,1487 size=700x404 on=G03
2026-12-02 08:20:30 UTC  APPLY  places=20 changed=9 page_sha256=5efd1810f96ae664ca13d348a263dacd86021fcf76280688756c88af0fa984b4 answers_sha256=ffefd8da691736f9e6b76fd3d8311f05ca410c4b3dc9de169114ca282ea13b9b unknown_commands=0
2026-12-02 08:20:30 UTC  DONE  all conditions hold
2026-12-02 08:23:06 UTC  APPLY  places=20 changed=9 page_sha256=5efd1810f96ae664ca13d348a263dacd86021fcf76280688756c88af0fa984b4 answers_sha256=f5112b95227abb3486f1c682ed3e34e9a80a4041fdd8b68160b88c82b37abef3 unknown_commands=0
2026-12-02 08:23:06 UTC  DONE  all conditions hold
2026-12-02 08:25:20 UTC  DONE  all conditions hold
2026-12-02 08:30:34 UTC  DONE  all conditions hold
```
