# How the run worked: Q40_02_40_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_02_40_010

Page: cote 40, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:21 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-02 11:56:31 UTC  CROP  P01 P01_c01.jpg scan_box=1123,173,1497,249 size=700x142
2026-12-02 11:56:31 UTC  CROP  P02 P02_c01.jpg scan_box=1446,263,1565,326 size=700x371
2026-12-02 11:56:32 UTC  CROP  P03 P03_c01.jpg scan_box=831,434,936,516 size=700x547
2026-12-02 11:56:32 UTC  CROP  P04 P04_c01.jpg scan_box=710,526,776,598 size=642x700
2026-12-02 11:56:32 UTC  CROP  P04 P04_c02.jpg scan_box=1018,540,1163,636 size=700x463
2026-12-02 11:56:32 UTC  CROP  P06 P06_c01.jpg scan_box=1433,718,1608,806 size=700x352
2026-12-02 11:56:32 UTC  CROP  P07 P07_c01.jpg scan_box=787,811,934,876 size=700x310
2026-12-02 11:56:32 UTC  CROP  P08 P08_c01.jpg scan_box=541,1216,859,1302 size=700x189
2026-12-02 11:56:33 UTC  CROP  P09 P09_c01.jpg scan_box=947,1282,1649,1388 size=700x106
2026-12-02 11:56:33 UTC  CROP  P10 P10_c01.jpg scan_box=449,1544,1079,1643 size=700x110
2026-12-02 11:56:33 UTC  CROP  P11 P11_c01.jpg scan_box=1525,1544,1665,1621 size=700x385
2026-12-02 11:56:33 UTC  CROP  P12 P12_c01.jpg scan_box=1198,1621,1356,1694 size=700x323
2026-12-02 11:56:33 UTC  CROP  P13 P13_c01.jpg scan_box=490,1699,717,1802 size=700x318
2026-12-02 11:56:34 UTC  CROP  P13 P13_c02.jpg scan_box=831,1689,1194,1784 size=700x183
2026-12-02 11:56:34 UTC  CROP  P14 P14_c01.jpg scan_box=788,2079,1224,2161 size=700x132
2026-12-02 11:56:34 UTC  CROP  P14 P14_c02.jpg scan_box=397,2137,559,2208 size=700x307
2026-12-02 11:56:34 UTC  CROP  P16 P16_c01.jpg scan_box=134,1014,250,1166 size=534x700 on=page.jpg
2026-12-02 11:59:43 UTC  READINGS  places=15 letters=30 seen_sha256=a4ec25e609691899d7b57686d3a9f8d8533a7c98e9ec03b216d2c05e2fba97d0
2026-12-02 12:01:02 UTC  CROP  P04 P04_c03.jpg scan_box=403,560,501,615 size=700x393
2026-12-02 12:01:03 UTC  CROP  X01 X01_c01.jpg scan_box=1448,1290,1677,1501 size=700x645 on=G03
2026-12-02 12:04:08 UTC  APPLY  places=15 changed=5 page_sha256=fe57666657d11ce390f6c7cbad265f62dc2fbbae1ee66fa9b9c5cddf7e6dfcf8 answers_sha256=67de81aa148dd1c2a491d56e56063963f4d2d922f5351f0b3e21c8d616949d3d unknown_commands=0
2026-12-02 12:04:08 UTC  DONE  all conditions hold
2026-12-02 12:22:28 UTC  DONE  all conditions hold
```
