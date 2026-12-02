# How the run worked: Q130_02_130_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_02_130_011

Page: cote 130, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:47 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=23
2026-12-02 12:47:10 UTC  CROP  P02 P02_c01.jpg scan_box=396,381,530,507 size=700x658 on=page.jpg
2026-12-02 12:47:10 UTC  CROP  P03 P03_c01.jpg scan_box=599,381,717,518 size=603x700 on=page.jpg
2026-12-02 12:47:11 UTC  CROP  P04 P04_c01.jpg scan_box=1151,536,1335,657 size=700x460
2026-12-02 12:47:11 UTC  CROP  P04 P04_c02.jpg scan_box=1335,545,1596,654 size=700x292
2026-12-02 12:47:11 UTC  CROP  P05 P05_c01.jpg scan_box=471,831,973,941 size=700x153
2026-12-02 12:47:12 UTC  CROP  P06 P06_c01.jpg scan_box=755,934,1283,1033 size=700x131
2026-12-02 12:47:12 UTC  CROP  P07 P07_c01.jpg scan_box=1372,940,1636,1025 size=700x225
2026-12-02 12:47:12 UTC  CROP  P08 P08_c01.jpg scan_box=872,1034,1376,1137 size=700x143
2026-12-02 12:47:12 UTC  CROP  P09 P09_c01.jpg scan_box=848,1157,1399,1262 size=700x133
2026-12-02 12:47:13 UTC  CROP  P10 P10_c01.jpg scan_box=757,1296,1150,1384 size=700x157
2026-12-02 12:47:14 UTC  CROP  P11 P11_c01.jpg scan_box=261,1404,729,1490 size=700x129
2026-12-02 12:47:14 UTC  CROP  P14 P14_c01.jpg scan_box=1226,1480,1646,1606 size=700x210
2026-12-02 12:47:14 UTC  CROP  P16 P16_c01.jpg scan_box=717,1744,915,1822 size=700x276
2026-12-02 12:47:15 UTC  CROP  P17 P17_c01.jpg scan_box=976,1694,1242,1824 size=700x342
2026-12-02 12:47:15 UTC  CROP  P19 P19_c01.jpg scan_box=1459,1724,1636,1797 size=700x289
2026-12-02 12:47:15 UTC  CROP  P20 P20_c01.jpg scan_box=253,1965,761,2063 size=700x135
2026-12-02 12:47:16 UTC  CROP  P22 P22_c01.jpg scan_box=1296,1908,1541,1971 size=700x180
2026-12-02 12:47:16 UTC  CROP  P23 P23_c01.jpg scan_box=383,2055,590,2143 size=700x298
2026-12-02 12:47:17 UTC  CROP  P24 P24_c01.jpg scan_box=685,2079,801,2140 size=700x368
2026-12-02 12:47:17 UTC  CROP  P26 P26_c01.jpg scan_box=1051,2035,1396,2129 size=700x191
2026-12-02 12:48:13 UTC  CROP  P03 P03_c02.jpg scan_box=748,30,885,156 size=700x644 on=page.jpg
2026-12-02 12:48:14 UTC  CROP  P01 P01_c01.jpg scan_box=141,388,286,534 size=695x700 on=page.jpg
2026-12-02 12:48:14 UTC  CROP  P06 P06_c02.jpg scan_box=909,934,973,984 size=700x547
2026-12-02 12:49:32 UTC  READINGS  places=18 letters=34 seen_sha256=ec31f47db5d5e5bb5486ca2f2f23484b93cc7a434b935848beb1b8c7dfdc4848
2026-12-02 12:51:47 UTC  CROP  P11 P11_c02.jpg scan_box=803,1388,966,1458 size=700x301
2026-12-02 12:53:10 UTC  APPLY  places=18 changed=8 page_sha256=71b10782f2ae1c8062b112e30c6561af33691987adf88a3d180077bc0cada3a0 answers_sha256=a485b1a9e96f183abb3766db53aa4738607481fa14355301401e49f22156f527 unknown_commands=0
2026-12-02 12:53:10 UTC  DONE  all conditions hold
2026-12-02 13:14:22 UTC  DONE  all conditions hold
```
