# How the run worked: Q31_01_31_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_01_31_056

Page: cote 31, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:08 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 09:12:09 UTC  CROP  P01 P01_c01.jpg scan_box=179,139,475,431 size=700x691
2026-12-02 09:12:09 UTC  CROP  P02 P02_c01.jpg scan_box=137,190,580,275 size=700x134
2026-12-02 09:12:10 UTC  CROP  P04 P04_c01.jpg scan_box=828,128,1158,212 size=700x178
2026-12-02 09:12:10 UTC  CROP  P06 P06_c01.jpg scan_box=845,189,1105,304 size=700x310
2026-12-02 09:12:10 UTC  CROP  P09 P09_c01.jpg scan_box=1403,715,1672,806 size=700x237
2026-12-02 09:12:10 UTC  CROP  P11 P11_c01.jpg scan_box=1364,912,1657,1028 size=700x277
2026-12-02 09:12:10 UTC  CROP  P12 P12_c01.jpg scan_box=1039,992,1657,1124 size=700x150
2026-12-02 09:12:10 UTC  CROP  P13 P13_c01.jpg scan_box=636,1138,1319,1369 size=700x237
2026-12-02 09:12:10 UTC  CROP  P14 P14_c01.jpg scan_box=890,1479,1118,1547 size=700x209
2026-12-02 09:12:11 UTC  CROP  P15 P15_c01.jpg scan_box=1330,1543,1478,1612 size=700x326
2026-12-02 09:12:11 UTC  CROP  P16 P16_c01.jpg scan_box=965,1626,1208,1689 size=700x181
2026-12-02 09:12:11 UTC  CROP  P17 P17_c01.jpg scan_box=487,1896,746,1960 size=700x173
2026-12-02 09:12:11 UTC  CROP  P18 P18_c01.jpg scan_box=1093,1937,1211,2004 size=700x397
2026-12-02 09:12:11 UTC  CROP  P19 P19_c01.jpg scan_box=904,1998,1075,2069 size=700x291
2026-12-02 09:13:25 UTC  CROP  P12 P12_c02.jpg scan_box=235,997,895,1129 size=700x140
2026-12-02 09:14:21 UTC  READINGS  places=14 letters=28 seen_sha256=821b2b46773cb777e7a419f851af9659754be2ad292112c62bc8bba4b6cf4b82
2026-12-02 09:16:18 UTC  CROP  P12 P12_c03.jpg scan_box=1322,1045,1528,1097 size=700x177
2026-12-02 09:16:18 UTC  CROP  X01 X01_c01.jpg scan_box=1196,938,1512,1058 size=700x266 on=G02
2026-12-02 09:17:04 UTC  CROP  X02 X02_c01.jpg scan_box=950,1542,1298,1618 size=700x153 on=G04
2026-12-02 09:17:04 UTC  CROP  X03 X03_c01.jpg scan_box=1290,1806,1650,1935 size=700x251 on=page.jpg
2026-12-02 09:19:00 UTC  APPLY  places=14 changed=9 page_sha256=6b810a03b2cb73ff3edf6bd145c7a364eb0ecbab822c7a4a85a834c34901f47d answers_sha256=eb5665c6b59ccae832aef631c56968630e253af2a272fcd3c0862c7f736d747b unknown_commands=0
2026-12-02 09:19:00 UTC  DONE  all conditions hold
2026-12-02 09:20:16 UTC  APPLY  places=14 changed=9 page_sha256=b9c7b8c9523337d843b6cc4e36aad5e1735e1174af37182295236bfff1710f9e answers_sha256=58401e29995a8e0c1a8f58ace3d4ee6e4d7b1e174db136fa445df091064c8552 unknown_commands=0
2026-12-02 09:20:16 UTC  DONE  all conditions hold
2026-12-02 09:38:56 UTC  APPLY  places=14 changed=9 page_sha256=b9c7b8c9523337d843b6cc4e36aad5e1735e1174af37182295236bfff1710f9e answers_sha256=f73d5bc7d7d7a48b3e2dc5513fb6bda0b3a9999511a40918a93077008688cdf3 unknown_commands=0
2026-12-02 09:38:56 UTC  DONE  all conditions hold
2026-12-02 09:40:54 UTC  DONE  all conditions hold
```
