# How the run worked: Q131_02_131_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_02_131_012

Page: cote 131, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:33 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=18
2026-12-02 08:22:45 UTC  CROP  P01 P01_c01.jpg scan_box=814,36,923,146 size=694x700
2026-12-02 08:22:45 UTC  CROP  P02 P02_c01.jpg scan_box=1275,84,1404,148 size=700x347
2026-12-02 08:22:45 UTC  CROP  P04 P04_c01.jpg scan_box=1915,377,2099,457 size=700x304
2026-12-02 08:22:45 UTC  CROP  P05 P05_c01.jpg scan_box=1978,560,2136,646 size=700x381
2026-12-02 08:22:45 UTC  CROP  P06 P06_c01.jpg scan_box=581,723,686,826 size=700x687 on=M01
2026-12-02 08:22:45 UTC  CROP  P07 P07_c01.jpg scan_box=1322,756,1422,833 size=700x539
2026-12-02 08:22:46 UTC  CROP  P08 P08_c01.jpg scan_box=1604,814,1758,877 size=700x286
2026-12-02 08:22:46 UTC  CROP  P09 P09_c01.jpg scan_box=1744,894,2132,1076 size=700x328
2026-12-02 08:22:46 UTC  CROP  P10 P10_c01.jpg scan_box=565,1136,679,1239 size=700x632 on=M01
2026-12-02 08:22:46 UTC  CROP  P11 P11_c01.jpg scan_box=818,1161,1184,1254 size=700x178
2026-12-02 08:22:46 UTC  CROP  P12 P12_c01.jpg scan_box=1718,1310,1992,1439 size=700x330
2026-12-02 08:22:46 UTC  CROP  P13 P13_c01.jpg scan_box=856,1474,1177,1536 size=700x135
2026-12-02 08:22:47 UTC  CROP  P14 P14_c01.jpg scan_box=1572,1457,1652,1520 size=700x551
2026-12-02 08:22:47 UTC  CROP  P15 P15_c01.jpg scan_box=1133,1519,1584,1594 size=700x116
2026-12-02 08:22:47 UTC  CROP  P16 P16_c01.jpg scan_box=1539,1545,1763,1616 size=700x222
2026-12-02 08:22:47 UTC  CROP  P17 P17_c01.jpg scan_box=1747,1520,2151,1655 size=700x234 on=G05
2026-12-02 08:22:47 UTC  CROP  P18 P18_c01.jpg scan_box=1764,1118,2090,1263 size=700x311 on=G04
2026-12-02 08:22:47 UTC  CROP  P19 P19_c01.jpg scan_box=1527,235,2032,350 size=700x159 on=G01
2026-12-02 08:22:48 UTC  CROP  P22 P22_c01.jpg scan_box=16,18,414,427 size=681x700
2026-12-02 08:22:48 UTC  CROP  P23 P23_c01.jpg scan_box=424,72,596,672 size=201x700
2026-12-02 08:22:48 UTC  CROP  P24 P24_c01.jpg scan_box=19,1009,542,1484 size=700x636
2026-12-02 08:24:36 UTC  CROP  P18 P18_c02.jpg scan_box=1504,1573,2127,1664 size=700x102 on=G06
2026-12-02 08:25:24 UTC  READINGS  places=21 letters=38 seen_sha256=818949d2ab8ea6aa2b3398944d923c1a1c6191675270ce0983d891c5145fa108
2026-12-02 08:27:15 UTC  CROP  P08 P08_c02.jpg scan_box=1353,817,1594,875 size=700x168 on=G03
2026-12-02 08:27:15 UTC  CROP  P18 P18_c03.jpg scan_box=328,675,745,1420 size=392x700 on=page.jpg
2026-12-02 08:27:15 UTC  CROP  P22 P22_c02.jpg scan_box=16,372,410,985 size=450x700 on=M01
2026-12-02 08:31:00 UTC  APPLY  places=21 changed=18 page_sha256=b45ba88a2840d16b82fb1b4d491b93be5a474592e4b274e75bcf078415f2a141 answers_sha256=a9118bdbd2ea098a32f386bfcfa0f2d3c06216f0312dda32588605817a3b409a unknown_commands=0
2026-12-02 08:31:00 UTC  DONE  all conditions hold
2026-12-02 09:00:14 UTC  APPLY  places=21 changed=18 page_sha256=9b9166e4a6191f27932124cdf3291347c0ff4641c55b7661818bfb041b9116e4 answers_sha256=186b2c734d814ac23bb85bc1a3f43528d8b997258e0eac059f74e3e4bdee18b3 unknown_commands=0
2026-12-02 09:00:14 UTC  DONE  all conditions hold
2026-12-02 09:01:53 UTC  APPLY  places=21 changed=18 page_sha256=9b9166e4a6191f27932124cdf3291347c0ff4641c55b7661818bfb041b9116e4 answers_sha256=1571c08c618a4e3091a02e3cd328c91a144689d740d3c8bed78482493a992b04 unknown_commands=0
2026-12-02 09:01:53 UTC  DONE  all conditions hold
2026-12-02 09:05:02 UTC  DONE  all conditions hold
```
