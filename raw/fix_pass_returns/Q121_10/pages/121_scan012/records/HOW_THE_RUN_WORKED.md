# How the run worked: Q121_10_121_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_10_121_012

Page: cote 121, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:27 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=33
2026-12-02 09:05:54 UTC  CROP  P01 P01_c01.jpg scan_box=454,151,868,251 size=700x169
2026-12-02 09:05:54 UTC  CROP  P01 P01_c02.jpg scan_box=934,168,1224,270 size=700x246
2026-12-02 09:05:54 UTC  CROP  P03 P03_c01.jpg scan_box=993,425,1175,523 size=700x377
2026-12-02 09:05:54 UTC  CROP  P04 P04_c01.jpg scan_box=1104,522,1206,612 size=700x618
2026-12-02 09:05:54 UTC  CROP  P05 P05_c01.jpg scan_box=1385,526,1620,629 size=700x307
2026-12-02 09:05:55 UTC  CROP  P07 P07_c01.jpg scan_box=234,705,650,824 size=700x200
2026-12-02 09:05:55 UTC  CROP  P08 P08_c01.jpg scan_box=908,835,1358,912 size=700x120 on=G03
2026-12-02 09:05:55 UTC  CROP  P09 P09_c01.jpg scan_box=496,938,613,1001 size=700x377
2026-12-02 09:05:55 UTC  CROP  P13 P13_c01.jpg scan_box=322,1297,926,1402 size=700x122
2026-12-02 09:05:55 UTC  CROP  P13 P13_c02.jpg scan_box=921,1302,1621,1401 size=700x99
2026-12-02 09:05:55 UTC  CROP  P14 P14_c01.jpg scan_box=263,1381,1008,1456 size=700x70
2026-12-02 09:05:55 UTC  CROP  P15 P15_c01.jpg scan_box=1205,1453,1295,1526 size=700x568
2026-12-02 09:05:56 UTC  CROP  P16 P16_c01.jpg scan_box=1359,1453,1471,1527 size=700x462
2026-12-02 09:05:56 UTC  CROP  P17 P17_c01.jpg scan_box=304,1746,408,1832 size=700x579
2026-12-02 09:05:56 UTC  CROP  P19 P19_c01.jpg scan_box=802,1686,1205,1815 size=700x224
2026-12-02 09:05:56 UTC  CROP  P20 P20_c01.jpg scan_box=1105,1839,1212,1921 size=700x536
2026-12-02 09:05:56 UTC  CROP  P21 P21_c01.jpg scan_box=1295,1835,1388,1905 size=700x527
2026-12-02 09:05:56 UTC  CROP  P23 P23_c01.jpg scan_box=462,2026,561,2107 size=700x573
2026-12-02 09:05:56 UTC  CROP  P25 P25_c01.jpg scan_box=278,2099,1151,2177 size=700x63
2026-12-02 09:05:57 UTC  CROP  P26 P26_c01.jpg scan_box=273,2178,453,2255 size=700x299
2026-12-02 09:05:57 UTC  CROP  P28 P28_c01.jpg scan_box=660,2149,1195,2246 size=700x127
2026-12-02 09:05:57 UTC  CROP  P29 P29_c01.jpg scan_box=310,2272,535,2336 size=700x199
2026-12-02 09:05:57 UTC  CROP  P31 P31_c01.jpg scan_box=1050,2258,1145,2321 size=700x464
2026-12-02 09:05:57 UTC  CROP  P33 P33_c01.jpg scan_box=1496,2249,1630,2325 size=700x397
2026-12-02 09:05:58 UTC  CROP  P34 P34_c01.jpg scan_box=39,1016,220,1555 size=235x700 on=page.jpg
2026-12-02 09:05:58 UTC  CROP  P34 P34_c02.jpg scan_box=35,542,236,1045 size=280x700 on=page.jpg
2026-12-02 09:07:15 UTC  READINGS  places=26 letters=52 seen_sha256=59cca68d296861d1f9f87f02229bb5df98f7f5b987d03fd4c9d02968fe984704
2026-12-02 09:10:03 UTC  APPLY  places=26 changed=11 page_sha256=5ef3b19e22d82617628e005059f3bf77c18a09c2bca640848f4dd59955315bb3 answers_sha256=5d4f58dc401a98907fed5b06d0d3ec02167ee45873c28c7ebd15d5b2f6bbd218 unknown_commands=0
2026-12-02 09:10:03 UTC  DONE  all conditions hold
2026-12-02 09:33:22 UTC  CROP  X01 X01_c01.jpg scan_box=1465,2011,1587,2097 size=700x493 on=G05
2026-12-02 09:34:39 UTC  APPLY  places=26 changed=9 page_sha256=042c84591e49f324c1e720303e63fa9b51ec3327cbbb4403f0ded77767ce44f4 answers_sha256=2620423f2b3a789a95dc6ab8126f46faa5cc387d16d798310d52b48bd30bb4e6 unknown_commands=0
2026-12-02 09:34:39 UTC  DONE  all conditions hold
2026-12-02 09:37:26 UTC  APPLY  places=26 changed=10 page_sha256=103b4aaba95952af570f2ce157f1d9c93bb12ca8b1638e0c5250cef9733483d7 answers_sha256=f4a208eb5e550ca46662b4faafc40f14c980a8d80f306bb310aca6c5884a9f71 unknown_commands=0
2026-12-02 09:37:26 UTC  DONE  all conditions hold
2026-12-02 09:39:25 UTC  APPLY  places=26 changed=10 page_sha256=103b4aaba95952af570f2ce157f1d9c93bb12ca8b1638e0c5250cef9733483d7 answers_sha256=ff258ec75e95e72056418359d403cc52f9b82d828ccbd5732bf2d91763c49a38 unknown_commands=0
2026-12-02 09:39:25 UTC  DONE  all conditions hold
2026-12-02 09:42:44 UTC  CROP  P26 P26_c02.jpg scan_box=1245,2092,1570,2169 size=700x166
2026-12-02 09:44:01 UTC  APPLY  places=26 changed=10 page_sha256=225e422a5e2d4e370d335943c2c3629ae131e4754f9d406316018958733b4497 answers_sha256=a9e92bcd79fef2c15c6946fc2cc5e73f434a4a409eac2dc13637c8f547c42356 unknown_commands=0
2026-12-02 09:44:02 UTC  DONE  all conditions hold
2026-12-02 09:49:07 UTC  DONE  all conditions hold
```
