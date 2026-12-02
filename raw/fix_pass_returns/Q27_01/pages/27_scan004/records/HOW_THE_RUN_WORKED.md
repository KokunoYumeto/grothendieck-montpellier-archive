# How the run worked: Q27_01_27_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_01_27_004

Page: cote 27, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:43 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=32
2026-12-02 08:29:26 UTC  CROP  P01 P01_c01.jpg scan_box=568,171,713,242 size=700x343
2026-12-02 08:29:26 UTC  CROP  P02 P02_c01.jpg scan_box=1270,185,1355,240 size=700x453
2026-12-02 08:29:27 UTC  CROP  P04 P04_c01.jpg scan_box=1362,243,1425,303 size=700x667
2026-12-02 08:29:27 UTC  CROP  P07 P07_c01.jpg scan_box=382,449,501,517 size=700x400
2026-12-02 08:29:27 UTC  CROP  P11 P11_c01.jpg scan_box=1480,684,1560,729 size=700x394
2026-12-02 08:29:27 UTC  CROP  P12 P12_c01.jpg scan_box=438,730,668,803 size=700x222
2026-12-02 08:29:27 UTC  CROP  P13 P13_c01.jpg scan_box=285,811,372,870 size=700x475
2026-12-02 08:29:27 UTC  CROP  P16 P16_c01.jpg scan_box=823,924,947,1012 size=700x497
2026-12-02 08:29:27 UTC  CROP  P17 P17_c01.jpg scan_box=1102,955,1173,1018 size=700x621
2026-12-02 08:29:28 UTC  CROP  P18 P18_c01.jpg scan_box=1237,964,1493,1020 size=700x153
2026-12-02 08:29:28 UTC  CROP  P19 P19_c01.jpg scan_box=200,1253,426,1315 size=700x192
2026-12-02 08:29:28 UTC  CROP  P20 P20_c01.jpg scan_box=1011,1249,1178,1325 size=700x319
2026-12-02 08:29:28 UTC  CROP  P21 P21_c01.jpg scan_box=1142,1226,1487,1319 size=700x189
2026-12-02 08:29:28 UTC  CROP  P22 P22_c01.jpg scan_box=361,1325,428,1385 size=700x627
2026-12-02 08:29:28 UTC  CROP  P24 P24_c01.jpg scan_box=1283,1329,1353,1406 size=636x700
2026-12-02 08:29:28 UTC  CROP  P25 P25_c01.jpg scan_box=224,1395,290,1450 size=700x583
2026-12-02 08:29:29 UTC  CROP  P26 P26_c01.jpg scan_box=350,1529,528,1605 size=700x299
2026-12-02 08:29:29 UTC  CROP  P26 P26_c02.jpg scan_box=797,1524,1097,1610 size=700x201
2026-12-02 08:29:29 UTC  CROP  P27 P27_c01.jpg scan_box=491,1697,665,1761 size=700x257
2026-12-02 08:29:29 UTC  CROP  P28 P28_c01.jpg scan_box=1487,1700,1589,1767 size=700x460
2026-12-02 08:29:29 UTC  CROP  P32 P32_c01.jpg scan_box=1211,2042,1398,2105 size=700x236
2026-12-02 08:29:29 UTC  CROP  P09 P09_c01.jpg scan_box=782,532,963,592 size=700x232
2026-12-02 08:31:07 UTC  READINGS  places=20 letters=40 seen_sha256=07c08ffc4299c102ccc3541a22dcbe59dc1e8f41edce590606ef9ca62cc6349c
2026-12-02 08:32:18 UTC  CROP  X01 X01_c01.jpg scan_box=436,739,518,800 size=700x521 on=G03
2026-12-02 08:33:42 UTC  APPLY  places=20 changed=13 page_sha256=5c20359d0e0e267cb4dc9bd28415adaac9664117209a52cfb1c0018093ed9efc answers_sha256=29a5a719aaee83429b34e7ee449adb9985bd693b0bf87329f6b8717978af3565 unknown_commands=0
2026-12-02 08:33:42 UTC  DONE  all conditions hold
2026-12-02 08:57:40 UTC  APPLY  places=20 changed=13 page_sha256=5c20359d0e0e267cb4dc9bd28415adaac9664117209a52cfb1c0018093ed9efc answers_sha256=f0bfc1518d3f7d8a0c246a171fea566695a1937898199de44352f8cbebc1501f unknown_commands=0
2026-12-02 08:57:40 UTC  DONE  all conditions hold
2026-12-02 09:04:35 UTC  DONE  all conditions hold
```
