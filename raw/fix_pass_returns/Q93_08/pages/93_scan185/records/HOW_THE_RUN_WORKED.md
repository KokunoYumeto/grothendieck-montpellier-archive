# How the run worked: Q93_08_93_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_08_93_185

Page: cote 93, scan 185. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:29 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=23
2026-12-02 11:59:59 UTC  CROP  P01 P01_c01.jpg scan_box=570,61,962,121 size=700x107
2026-12-02 11:59:59 UTC  CROP  P02 P02_c01.jpg scan_box=1218,69,1296,124 size=700x494
2026-12-02 12:00:00 UTC  CROP  P03 P03_c01.jpg scan_box=427,151,822,248 size=700x172
2026-12-02 12:00:00 UTC  CROP  P03 P03_c02.jpg scan_box=888,132,1043,215 size=700x375
2026-12-02 12:00:00 UTC  CROP  P03 P03_c03.jpg scan_box=1047,134,1176,226 size=700x499
2026-12-02 12:00:00 UTC  CROP  P06 P06_c01.jpg scan_box=279,376,667,438 size=700x112
2026-12-02 12:00:00 UTC  CROP  P07 P07_c01.jpg scan_box=1031,424,1615,517 size=700x111
2026-12-02 12:00:01 UTC  CROP  P08 P08_c01.jpg scan_box=539,533,995,619 size=700x132 on=G02
2026-12-02 12:00:01 UTC  CROP  P08 P08_c02.jpg scan_box=1147,496,1407,607 size=700x299 on=G02
2026-12-02 12:00:01 UTC  CROP  P09 P09_c01.jpg scan_box=291,624,392,732 size=655x700
2026-12-02 12:00:01 UTC  CROP  P10 P10_c01.jpg scan_box=625,623,1224,721 size=700x115
2026-12-02 12:00:01 UTC  CROP  P11 P11_c01.jpg scan_box=308,768,552,848 size=700x230
2026-12-02 12:00:01 UTC  CROP  P12 P12_c01.jpg scan_box=516,790,956,878 size=700x140
2026-12-02 12:00:02 UTC  CROP  P12 P12_c02.jpg scan_box=953,772,1090,853 size=700x414
2026-12-02 12:00:02 UTC  CROP  P15 P15_c01.jpg scan_box=909,881,1397,980 size=700x142 on=G03
2026-12-02 12:00:02 UTC  CROP  P16 P16_c01.jpg scan_box=1378,865,1643,972 size=700x283 on=G03
2026-12-02 12:00:02 UTC  CROP  P18 P18_c01.jpg scan_box=580,1082,768,1169 size=700x324 on=G03
2026-12-02 12:00:02 UTC  CROP  P19 P19_c01.jpg scan_box=997,1068,1187,1127 size=700x217 on=G03
2026-12-02 12:00:03 UTC  CROP  P20 P20_c01.jpg scan_box=1331,1044,1466,1095 size=700x264 on=G03
2026-12-02 12:00:03 UTC  CROP  P22 P22_c01.jpg scan_box=1328,1207,1548,1269 size=700x197
2026-12-02 12:00:03 UTC  CROP  P23 P23_c01.jpg scan_box=1387,1313,1631,1372 size=700x169
2026-12-02 12:00:03 UTC  CROP  P25 P25_c01.jpg scan_box=288,1466,562,1675 size=700x534 on=page.jpg
2026-12-02 12:01:41 UTC  CROP  P23 P23_c02.jpg scan_box=1380,1294,1634,1342 size=700x132
2026-12-02 12:01:41 UTC  CROP  P03 P03_c04.jpg scan_box=296,184,405,242 size=700x372 on=G01
2026-12-02 12:02:17 UTC  READINGS  places=22 letters=44 seen_sha256=ebe2b3e89d985874c611e3842451d8774e818374bb5a3f5bff199c3fb7f49fce
2026-12-02 12:05:36 UTC  CROP  P12 P12_c03.jpg scan_box=695,791,792,848 size=700x411
2026-12-02 12:05:36 UTC  CROP  X01 X01_c01.jpg scan_box=296,1462,782,1671 size=700x301 on=page.jpg
2026-12-02 12:05:37 UTC  CROP  X02 X02_c01.jpg scan_box=1101,1428,1667,1656 size=700x282 on=page.jpg
2026-12-02 12:07:57 UTC  APPLY  places=22 changed=9 page_sha256=3a22e9a1de76911cef8e66dc65b36ef68c590cd557a013f02c5f14d610eef0e8 answers_sha256=6043c7c61ce93f05ae8d93dc1ccb5d9e7b8cd218416ce7ad54be495140b69fbe unknown_commands=0
2026-12-02 12:07:57 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  APPLY  places=22 changed=9 page_sha256=3a22e9a1de76911cef8e66dc65b36ef68c590cd557a013f02c5f14d610eef0e8 answers_sha256=5ba2c32f63ec7a13ca067fa6beeaa068cbb1bf0d5cf8253f94134ceb12b84a91 unknown_commands=0
2026-12-02 12:09:32 UTC  DONE  all conditions hold
2026-12-02 12:11:03 UTC  DONE  all conditions hold
```
