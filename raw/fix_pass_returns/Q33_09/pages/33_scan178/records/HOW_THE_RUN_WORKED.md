# How the run worked: Q33_09_33_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_09_33_178

Page: cote 33, scan 178. Written by tools/done.py from out/progress.log, 2026-12-02 14:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:25:44 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-02 13:28:19 UTC  CROP  P01 P01_c01.jpg scan_box=313,105,427,183 size=700x479
2026-12-02 13:28:19 UTC  CROP  P02 P02_c01.jpg scan_box=361,225,429,301 size=626x700
2026-12-02 13:28:19 UTC  CROP  P03 P03_c01.jpg scan_box=892,431,1002,556 size=616x700
2026-12-02 13:28:19 UTC  CROP  P03 P03_c02.jpg scan_box=1123,442,1257,539 size=700x507
2026-12-02 13:28:19 UTC  CROP  P04 P04_c01.jpg scan_box=800,604,980,698 size=700x366
2026-12-02 13:28:19 UTC  CROP  P05 P05_c01.jpg scan_box=462,907,593,995 size=700x470
2026-12-02 13:28:20 UTC  CROP  P05 P05_c02.jpg scan_box=698,913,793,1001 size=700x648
2026-12-02 13:28:20 UTC  CROP  P06 P06_c01.jpg scan_box=829,1026,971,1132 size=700x523
2026-12-02 13:28:20 UTC  CROP  P07 P07_c01.jpg scan_box=307,1105,424,1187 size=700x491
2026-12-02 13:28:20 UTC  CROP  P08 P08_c01.jpg scan_box=709,1313,822,1409 size=700x595
2026-12-02 13:28:20 UTC  CROP  P08 P08_c02.jpg scan_box=975,1299,1130,1386 size=700x393
2026-12-02 13:28:20 UTC  CROP  P08 P08_c03.jpg scan_box=1205,1305,1363,1408 size=700x456
2026-12-02 13:28:21 UTC  CROP  P09 P09_c01.jpg scan_box=973,1455,1316,1605 size=700x306 on=G03
2026-12-02 13:28:21 UTC  CROP  P09 P09_c02.jpg scan_box=1260,1720,1584,1857 size=700x296 on=G03
2026-12-02 13:28:21 UTC  CROP  P11 P11_c01.jpg scan_box=1000,1990,1169,2094 size=700x431
2026-12-02 13:31:03 UTC  READINGS  places=11 letters=21 seen_sha256=4d1669c5b4e561919caa67cc3f96ae25ff58f217a5f0c082ac5ce500ef6766b2
2026-12-02 13:33:26 UTC  CROP  P13 P13_c01.jpg scan_box=1347,1603,1579,1699 size=700x290 on=G03
2026-12-02 13:33:26 UTC  CROP  X01 X01_c01.jpg scan_box=1163,1528,1239,1595 size=700x617 on=G03
2026-12-02 13:36:00 UTC  APPLY  places=11 changed=10 page_sha256=f5c68abb5c9ea7dedd4f05cdd479a69cb852a412832443e3f4837900f4a41ac1 answers_sha256=1f55a0f8147e311243f55fe718971144767dc254ae1f4a948e2c346ba95b1a3d unknown_commands=0
2026-12-02 13:36:00 UTC  DONE  all conditions hold
2026-12-02 14:17:52 UTC  DONE  all conditions hold
```
