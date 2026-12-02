# How the run worked: Q80_08_80_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_08_80_047

Page: cote 80, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: P30 (none (G05 x1.00)).

## The log

```
2026-12-02 11:28:03 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=32
2026-12-02 11:29:42 UTC  CROP  P04 P04_c01.jpg scan_box=1424,114,1651,211 size=700x299
2026-12-02 11:29:43 UTC  CROP  P05 P05_c01.jpg scan_box=272,213,495,315 size=700x320
2026-12-02 11:29:43 UTC  CROP  P17 P17_c01.jpg scan_box=1002,991,1226,1105 size=700x356
2026-12-02 11:29:43 UTC  CROP  P23 P23_c01.jpg scan_box=249,1364,912,1504 size=700x148
2026-12-02 11:29:43 UTC  CROP  P24 P24_c01.jpg scan_box=991,1436,1086,1502 size=700x486
2026-12-02 11:29:44 UTC  CROP  P25 P25_c01.jpg scan_box=676,1493,1157,1640 size=700x214
2026-12-02 11:29:44 UTC  CROP  P25 P25_c02.jpg scan_box=1009,1597,1449,1716 size=700x189
2026-12-02 11:29:44 UTC  CROP  P29 P29_c01.jpg scan_box=1238,2030,1467,2154 size=700x379
2026-12-02 11:29:44 UTC  CROP  P33 P33_c01.jpg scan_box=28,49,358,479 size=537x700 on=G01
2026-12-02 11:29:44 UTC  CROP  P02 P02_c01.jpg scan_box=1429,43,1549,125 size=700x478
2026-12-02 11:29:45 UTC  CROP  P03 P03_c01.jpg scan_box=263,118,797,206 size=700x115
2026-12-02 11:29:45 UTC  CROP  P06 P06_c01.jpg scan_box=663,202,940,307 size=700x265
2026-12-02 11:29:45 UTC  CROP  P10 P10_c01.jpg scan_box=1317,619,1482,677 size=700x246
2026-12-02 11:29:45 UTC  CROP  P16 P16_c01.jpg scan_box=290,1023,854,1137 size=700x141
2026-12-02 11:29:45 UTC  CROP  P19 P19_c01.jpg scan_box=1490,999,1598,1065 size=700x428
2026-12-02 11:29:46 UTC  CROP  P21 P21_c01.jpg scan_box=1136,1086,1382,1170 size=700x239 on=G02
2026-12-02 11:29:46 UTC  CROP  P27 P27_c01.jpg scan_box=632,1840,772,1891 size=700x255
2026-12-02 11:29:46 UTC  CROP  P31 P31_c01.jpg scan_box=1234,2173,1543,2257 size=700x190
2026-12-02 11:31:24 UTC  READINGS  places=20 letters=39 seen_sha256=a6011c06cdaa78853d8b149254f8cb48c864788cb9a3c6fb8f01db7b2632ed13
2026-12-02 11:34:22 UTC  CROP  P32 P32_c01.jpg scan_box=875,2248,993,2342 size=700x558
2026-12-02 11:34:22 UTC  CROP  P33 P33_c02.jpg scan_box=37,53,361,311 size=700x557 on=G01
2026-12-02 11:34:23 UTC  CROP  P33 P33_c03.jpg scan_box=20,261,254,478 size=700x649 on=G01
2026-12-02 11:34:23 UTC  CROP  P25 P25_c03.jpg scan_box=675,1647,806,1726 size=700x422
2026-12-02 11:38:23 UTC  APPLY  places=20 changed=10 page_sha256=a9b831cb7c9c79f146208a82740afcc574bfbbba894951ab9d459e02ad4cd62f answers_sha256=0bef7d44f0276442f3114731bad4f38f61fc996062e8784849673aba1171147e unknown_commands=0
2026-12-02 11:38:23 UTC  DONE  all conditions hold
2026-12-02 12:10:46 UTC  DONE  all conditions hold
```
