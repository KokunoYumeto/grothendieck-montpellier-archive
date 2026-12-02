# How the run worked: Q86_04_86_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_04_86_020

Page: cote 86, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:54 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-02 13:13:55 UTC  CROP  P03 P03_c01.jpg scan_box=206,775,744,879 size=700x135
2026-12-02 13:13:55 UTC  CROP  P04 P04_c01.jpg scan_box=1434,742,1586,847 size=700x484
2026-12-02 13:13:55 UTC  CROP  P05 P05_c01.jpg scan_box=1188,843,1350,941 size=700x423
2026-12-02 13:13:56 UTC  CROP  P06 P06_c01.jpg scan_box=394,953,1221,1063 size=700x93
2026-12-02 13:13:56 UTC  CROP  P08 P08_c01.jpg scan_box=1382,1147,1537,1206 size=700x266
2026-12-02 13:13:56 UTC  CROP  P09 P09_c01.jpg scan_box=764,1541,1096,1661 size=700x253
2026-12-02 13:13:56 UTC  CROP  P10 P10_c01.jpg scan_box=1462,1508,1611,1625 size=700x550
2026-12-02 13:13:56 UTC  CROP  P12 P12_c01.jpg scan_box=1348,1751,1554,1843 size=700x313
2026-12-02 13:13:56 UTC  CROP  P13 P13_c01.jpg scan_box=345,1869,746,1978 size=700x190
2026-12-02 13:13:57 UTC  CROP  P13 P13_c02.jpg scan_box=687,1882,1106,1968 size=700x144
2026-12-02 13:13:57 UTC  CROP  P15 P15_c01.jpg scan_box=238,2254,498,2335 size=700x218
2026-12-02 13:13:57 UTC  CROP  P16 P16_c01.jpg scan_box=1304,2245,1637,2348 size=700x217
2026-12-02 13:13:57 UTC  CROP  P17 P17_c01.jpg scan_box=12,1249,497,1505 size=700x369 on=page.jpg
2026-12-02 13:14:32 UTC  CROP  P06 P06_c02.jpg scan_box=409,979,776,1054 size=700x143
2026-12-02 13:15:34 UTC  READINGS  places=12 letters=23 seen_sha256=472e782f54c3c76cca46faae00a655542a8c9a4558143791d02c4cc5ca83d70a
2026-12-02 13:19:21 UTC  APPLY  places=12 changed=2 page_sha256=9323f1be16c6e0bc0bc7a6211963f6123626d0fd7f325631372524ac1d54b2be answers_sha256=4244042e4fbc8d25e9939c6cabd6dd2398c436084bdbcc735ab4782b62b1509a unknown_commands=0
2026-12-02 13:19:21 UTC  DONE  all conditions hold
2026-12-02 13:26:57 UTC  APPLY  places=12 changed=2 page_sha256=0ada3baffbb3a0d94de8a4780e9fb0361c9ebc459c0847f05dd6709afe763b97 answers_sha256=e6240e1df024f1a2014a2994debb09c6df77a7ac7784af9c03bdd35fde793b74 unknown_commands=0
2026-12-02 13:26:57 UTC  DONE  all conditions hold
2026-12-02 13:50:11 UTC  CROP  X01 X01_c01.jpg scan_box=1480,863,1578,926 size=700x450 on=G02
2026-12-02 13:52:34 UTC  APPLY  places=12 changed=3 page_sha256=440374e434a3cf952254c9b49d3f53354b2c948cfe7ee6b1bb63b5cd38296b16 answers_sha256=37c6325a38ce49f0360c3d00a30fab31c3ae43218dca5927ead599d95fba8c7e unknown_commands=0
2026-12-02 13:52:34 UTC  DONE  all conditions hold
2026-12-02 13:55:33 UTC  DONE  all conditions hold
2026-12-02 13:57:13 UTC  DONE  all conditions hold
```
