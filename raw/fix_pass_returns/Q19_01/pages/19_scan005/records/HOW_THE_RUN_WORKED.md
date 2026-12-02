# How the run worked: Q19_01_19_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_01_19_005

Page: cote 19, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 10:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:37:58 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=24
2026-12-02 09:40:32 UTC  CROP  P03 P03_c01.jpg scan_box=680,45,1014,150 size=700x220
2026-12-02 09:40:32 UTC  CROP  P04 P04_c01.jpg scan_box=542,132,616,205 size=700x691
2026-12-02 09:40:32 UTC  CROP  P05 P05_c01.jpg scan_box=659,145,765,228 size=700x548
2026-12-02 09:40:32 UTC  CROP  P06 P06_c01.jpg scan_box=1102,126,1164,188 size=700x700
2026-12-02 09:40:33 UTC  CROP  P07 P07_c01.jpg scan_box=495,198,623,265 size=700x366
2026-12-02 09:40:33 UTC  CROP  P09 P09_c01.jpg scan_box=266,276,589,349 size=700x158
2026-12-02 09:40:33 UTC  CROP  P10 P10_c01.jpg scan_box=967,270,1184,329 size=700x190
2026-12-02 09:40:33 UTC  CROP  P11 P11_c01.jpg scan_box=1138,307,1255,379 size=700x431
2026-12-02 09:40:33 UTC  CROP  P13 P13_c01.jpg scan_box=643,584,886,647 size=700x181
2026-12-02 09:40:33 UTC  CROP  P15 P15_c01.jpg scan_box=249,760,337,811 size=700x406
2026-12-02 09:40:34 UTC  CROP  P16 P16_c01.jpg scan_box=590,776,808,863 size=700x279
2026-12-02 09:40:34 UTC  CROP  P16 P16_c02.jpg scan_box=914,764,1151,848 size=700x248
2026-12-02 09:40:34 UTC  CROP  P17 P17_c01.jpg scan_box=571,1323,949,1395 size=700x133
2026-12-02 09:40:34 UTC  CROP  P18 P18_c01.jpg scan_box=565,1495,1066,1583 size=700x123
2026-12-02 09:40:34 UTC  CROP  P19 P19_c01.jpg scan_box=1458,1446,1647,1539 size=700x344
2026-12-02 09:40:34 UTC  CROP  P20 P20_c01.jpg scan_box=835,1699,1181,1806 size=700x216
2026-12-02 09:40:35 UTC  CROP  P21 P21_c01.jpg scan_box=331,1787,718,1874 size=700x157
2026-12-02 09:40:35 UTC  CROP  P22 P22_c01.jpg scan_box=724,1808,902,1863 size=700x216
2026-12-02 09:40:35 UTC  CROP  P23 P23_c01.jpg scan_box=734,1839,1328,1913 size=700x87
2026-12-02 09:40:35 UTC  CROP  P24 P24_c01.jpg scan_box=518,1905,927,2015 size=700x188
2026-12-02 09:40:35 UTC  CROP  P24 P24_c02.jpg scan_box=1072,1877,1428,2018 size=700x277
2026-12-02 09:40:36 UTC  CROP  P25 P25_c01.jpg scan_box=0,113,333,394 size=700x591 on=page.jpg
2026-12-02 09:40:36 UTC  CROP  P26 P26_c01.jpg scan_box=15,291,318,466 size=700x404 on=page.jpg
2026-12-02 09:40:36 UTC  CROP  P27 P27_c01.jpg scan_box=0,356,299,712 size=588x700 on=page.jpg
2026-12-02 09:43:01 UTC  READINGS  places=23 letters=45 seen_sha256=fb3730d9d69ee38efeccb6fb23dc69daa486094ae31b9200ae659ca186758b90
2026-12-02 09:44:32 UTC  CROP  P15 P15_c02.jpg scan_box=759,698,874,752 size=700x329
2026-12-02 09:44:32 UTC  CROP  P26 P26_c02.jpg scan_box=170,280,250,345 size=700x569 on=page.jpg
2026-12-02 09:44:32 UTC  CROP  X01 X01_c01.jpg scan_box=227,939,735,1045 size=700x146 on=page.jpg
2026-12-02 09:45:32 UTC  CROP  P09 P09_c02.jpg scan_box=625,270,798,342 size=700x291
2026-12-02 09:47:18 UTC  APPLY  places=23 changed=8 page_sha256=a192d7fdfa4a5a3b88b912399f73bc5a29237de851ea9fa6975333aa18d0cc5b answers_sha256=3f80f87c30fcddd583f59c71f96ba5bc4d8943b506adf93cfb7b2f756108fdd9 unknown_commands=0
2026-12-02 09:47:18 UTC  DONE  all conditions hold
2026-12-02 10:05:13 UTC  DONE  all conditions hold
```
