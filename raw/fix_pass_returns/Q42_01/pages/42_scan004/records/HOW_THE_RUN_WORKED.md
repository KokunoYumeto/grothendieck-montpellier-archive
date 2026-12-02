# How the run worked: Q42_01_42_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_01_42_004

Page: cote 42, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:40 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=26
2026-12-02 11:41:49 UTC  CROP  P02 P02_c01.jpg scan_box=1315,307,1509,391 size=700x303
2026-12-02 11:41:50 UTC  CROP  P03 P03_c01.jpg scan_box=226,361,486,426 size=700x175
2026-12-02 11:41:50 UTC  CROP  P04 P04_c01.jpg scan_box=789,362,874,433 size=700x585
2026-12-02 11:41:50 UTC  CROP  P05 P05_c01.jpg scan_box=1353,396,1433,452 size=700x490
2026-12-02 11:41:50 UTC  CROP  P10 P10_c01.jpg scan_box=1078,546,1219,646 size=700x496
2026-12-02 11:41:51 UTC  CROP  P10 P10_c02.jpg scan_box=1329,562,1459,640 size=700x420
2026-12-02 11:41:51 UTC  CROP  P11 P11_c01.jpg scan_box=1537,581,1636,644 size=700x445
2026-12-02 11:41:51 UTC  CROP  P14 P14_c01.jpg scan_box=1068,627,1318,725 size=700x274
2026-12-02 11:41:51 UTC  CROP  P15 P15_c01.jpg scan_box=928,837,1154,956 size=700x369
2026-12-02 11:41:52 UTC  CROP  P16 P16_c01.jpg scan_box=937,1131,1564,1235 size=700x116
2026-12-02 11:41:52 UTC  CROP  P19 P19_c01.jpg scan_box=376,1580,478,1657 size=700x528
2026-12-02 11:41:52 UTC  CROP  P21 P21_c01.jpg scan_box=735,1769,919,1827 size=700x221
2026-12-02 11:41:52 UTC  CROP  P24 P24_c01.jpg scan_box=763,1917,825,1987 size=620x700
2026-12-02 11:41:53 UTC  CROP  P24 P24_c02.jpg scan_box=966,1928,1033,2008 size=586x700
2026-12-02 11:41:53 UTC  CROP  P25 P25_c01.jpg scan_box=419,2002,589,2083 size=700x334
2026-12-02 11:41:53 UTC  CROP  P26 P26_c01.jpg scan_box=873,2059,1027,2132 size=700x332
2026-12-02 11:43:08 UTC  READINGS  places=14 letters=28 seen_sha256=f22af31a87ceebcefda9768ae4da0489b251576f5d7f028ce5dbbba77de2746d
2026-12-02 11:44:11 UTC  CROP  P15 P15_c02.jpg scan_box=833,862,927,916 size=700x402
2026-12-02 11:44:11 UTC  CROP  P19 P19_c02.jpg scan_box=1519,1517,1621,1587 size=700x480
2026-12-02 11:45:16 UTC  APPLY  places=14 changed=5 page_sha256=a7c4d6958fbe1e3974c4671ac805f4ed30723f0c14176ae35caed021983f32e9 answers_sha256=ecca9970127d13e091283cbb65ebfe9b6de60ba9743ee0fbd1c29632abb29859 unknown_commands=0
2026-12-02 11:45:16 UTC  DONE  all conditions hold
2026-12-02 12:01:46 UTC  DONE  all conditions hold
```
