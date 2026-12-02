# How the run worked: Q149s_05_149_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_05_149_073

Page: cote 149, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:18 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 15:42:07 UTC  CROP  P03 P03_c01.jpg scan_box=322,1020,636,1133 size=700x252
2026-12-02 15:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=325,1156,657,1266 size=700x232
2026-12-02 15:42:08 UTC  CROP  P05 P05_c01.jpg scan_box=870,1143,1152,1248 size=700x261
2026-12-02 15:42:08 UTC  CROP  P06 P06_c01.jpg scan_box=714,1297,1031,1413 size=700x256
2026-12-02 15:42:09 UTC  CROP  P07 P07_c01.jpg scan_box=1177,1216,1505,1360 size=700x307
2026-12-02 15:42:09 UTC  CROP  P08 P08_c01.jpg scan_box=326,1470,655,1585 size=700x245
2026-12-02 15:42:09 UTC  CROP  P09 P09_c01.jpg scan_box=1155,1435,1279,1524 size=700x502
2026-12-02 15:42:10 UTC  CROP  P10 P10_c01.jpg scan_box=795,1588,928,1690 size=700x537
2026-12-02 15:42:10 UTC  CROP  P11 P11_c01.jpg scan_box=1046,1595,1137,1683 size=700x677
2026-12-02 15:42:11 UTC  CROP  P12 P12_c01.jpg scan_box=1509,1570,1637,1659 size=700x487
2026-12-02 15:42:11 UTC  CROP  P13 P13_c01.jpg scan_box=473,1719,742,1825 size=700x276
2026-12-02 15:42:11 UTC  CROP  P14 P14_c01.jpg scan_box=930,1712,1271,1824 size=700x230
2026-12-02 15:42:12 UTC  CROP  P16 P16_c01.jpg scan_box=1076,1971,1188,2051 size=700x500
2026-12-02 15:42:12 UTC  CROP  P21 P21_c01.jpg scan_box=320,2258,580,2347 size=700x240
2026-12-02 15:42:13 UTC  CROP  P22 P22_c01.jpg scan_box=19,1865,426,2314 size=635x700 on=G04
2026-12-02 15:42:13 UTC  CROP  P24 P24_c01.jpg scan_box=852,16,930,83 size=700x601 on=G01
2026-12-02 15:42:57 UTC  CROP  P09 P09_c02.jpg scan_box=1295,1429,1372,1516 size=620x700
2026-12-02 15:42:57 UTC  CROP  P22 P22_c02.jpg scan_box=16,2037,393,2334 size=700x551 on=G05
2026-12-02 15:43:44 UTC  READINGS  places=16 letters=29 seen_sha256=60e8fa1db03690be6bfa8476534901bcea129eed3a8fe17581374987fa7923be
2026-12-02 15:45:44 UTC  CROP  X01 X01_c01.jpg scan_box=1328,2169,1556,2268 size=700x304 on=G05
2026-12-02 15:47:34 UTC  APPLY  places=16 changed=9 page_sha256=dc605152c2a5cf8bd9a2c9763d54e99fd999cdc0ed12af176375bfab7cd082c5 answers_sha256=8120db1aea42815ffe593d3e4881dce9581fa2f7aecb5f2de1e96a2ad9880a40 unknown_commands=0
2026-12-02 15:47:34 UTC  DONE  all conditions hold
```
