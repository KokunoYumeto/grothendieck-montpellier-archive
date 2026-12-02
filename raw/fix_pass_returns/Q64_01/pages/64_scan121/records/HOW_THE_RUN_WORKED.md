# How the run worked: Q64_01_64_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_01_64_121

Page: cote 64, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:20 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 12:54:40 UTC  CROP  P01 P01_c01.jpg scan_box=671,51,822,132 size=700x375
2026-12-02 12:54:40 UTC  CROP  P02 P02_c01.jpg scan_box=568,166,809,263 size=700x282
2026-12-02 12:54:40 UTC  CROP  P03 P03_c01.jpg scan_box=1000,278,1239,365 size=700x255
2026-12-02 12:54:41 UTC  CROP  P04 P04_c01.jpg scan_box=537,360,818,475 size=700x286
2026-12-02 12:54:41 UTC  CROP  P05 P05_c01.jpg scan_box=719,479,951,560 size=700x244
2026-12-02 12:54:41 UTC  CROP  P08 P08_c01.jpg scan_box=680,677,767,794 size=521x700
2026-12-02 12:54:42 UTC  CROP  P09 P09_c01.jpg scan_box=591,817,976,929 size=700x204
2026-12-02 12:54:42 UTC  CROP  P09 P09_c02.jpg scan_box=976,753,1360,856 size=700x188
2026-12-02 12:54:42 UTC  CROP  P10 P10_c01.jpg scan_box=484,907,728,1020 size=700x324
2026-12-02 12:54:43 UTC  CROP  P10 P10_c02.jpg scan_box=731,898,906,1054 size=700x624
2026-12-02 12:54:43 UTC  CROP  P10 P10_c03.jpg scan_box=919,878,1287,986 size=700x205
2026-12-02 12:54:43 UTC  CROP  P10 P10_c04.jpg scan_box=1287,862,1638,969 size=700x213
2026-12-02 12:54:44 UTC  CROP  P11 P11_c01.jpg scan_box=530,1091,690,1217 size=700x551
2026-12-02 12:54:44 UTC  CROP  P12 P12_c01.jpg scan_box=669,1202,883,1285 size=700x271
2026-12-02 12:54:45 UTC  CROP  P13 P13_c01.jpg scan_box=1173,1157,1336,1258 size=700x434
2026-12-02 12:54:45 UTC  CROP  P14 P14_c01.jpg scan_box=1476,1252,1618,1346 size=700x463
2026-12-02 12:54:45 UTC  CROP  P15 P15_c01.jpg scan_box=663,1376,744,1468 size=616x700
2026-12-02 12:54:46 UTC  CROP  P16 P16_c01.jpg scan_box=1375,1327,1562,1421 size=700x352
2026-12-02 12:54:46 UTC  CROP  P18 P18_c01.jpg scan_box=776,1587,1045,1658 size=700x185
2026-12-02 12:54:46 UTC  CROP  P19 P19_c01.jpg scan_box=624,1639,853,1770 size=700x400
2026-12-02 12:54:46 UTC  CROP  P19 P19_c02.jpg scan_box=854,1626,1102,1745 size=700x336
2026-12-02 12:54:47 UTC  CROP  P20 P20_c01.jpg scan_box=514,1782,793,1909 size=700x319
2026-12-02 12:54:47 UTC  CROP  P20 P20_c02.jpg scan_box=877,1769,1173,1876 size=700x253
2026-12-02 12:56:10 UTC  READINGS  places=19 letters=37 seen_sha256=9d07ac09f69c76852120cdd68814793ac146d18a39082cc9e0d2cbc5a2c11df6
2026-12-02 12:57:41 UTC  CROP  X01 X01_c01.jpg scan_box=958,470,1068,558 size=700x560 on=G01
2026-12-02 12:59:18 UTC  APPLY  places=19 changed=8 page_sha256=2193239ed9816f16589d11b46a6f316f092db77a1eb24cd2310ea13b8ec3076b answers_sha256=8590215b04e0168d8a9402446a11daa06ace2aea1feec9f55cff00e92461ac67 unknown_commands=0
2026-12-02 12:59:18 UTC  DONE  all conditions hold
2026-12-02 13:23:30 UTC  DONE  all conditions hold
```
