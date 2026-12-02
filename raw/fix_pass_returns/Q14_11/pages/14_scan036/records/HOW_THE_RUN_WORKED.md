# How the run worked: Q14_11_14_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_11_14_036

Page: cote 14, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:39:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: P05 (none (G01 x1.00)).

## The log

```
2026-12-02 12:25:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-02 12:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=1069,163,1243,225 size=700x249
2026-12-02 12:26:10 UTC  CROP  P03 P03_c01.jpg scan_box=203,259,349,313 size=700x259
2026-12-02 12:26:11 UTC  CROP  P06 P06_c01.jpg scan_box=768,633,952,730 size=700x369
2026-12-02 12:26:11 UTC  CROP  P07 P07_c01.jpg scan_box=1178,591,1655,723 size=700x194
2026-12-02 12:26:11 UTC  CROP  P09 P09_c01.jpg scan_box=855,865,917,934 size=629x700
2026-12-02 12:26:11 UTC  CROP  P10 P10_c01.jpg scan_box=533,1142,725,1225 size=700x303
2026-12-02 12:26:12 UTC  CROP  P11 P11_c01.jpg scan_box=1582,1436,1672,1521 size=700x661
2026-12-02 12:26:12 UTC  CROP  P12 P12_c01.jpg scan_box=839,1905,1238,1992 size=700x153
2026-12-02 12:26:12 UTC  CROP  P13 P13_c01.jpg scan_box=1295,1920,1370,1979 size=700x551
2026-12-02 12:26:12 UTC  CROP  P15 P15_c01.jpg scan_box=118,1066,461,1184 size=700x241 on=G03
2026-12-02 12:26:13 UTC  CROP  P15 P15_c02.jpg scan_box=468,1037,794,1136 size=700x213 on=G03
2026-12-02 12:27:16 UTC  CROP  P15 P15_c03.jpg scan_box=300,1070,378,1132 size=700x556 on=G03
2026-12-02 12:27:42 UTC  READINGS  places=12 letters=24 seen_sha256=b42e13ef87a6c81c436040f10eb3e58cb4747c76547a3b0b7cb9d8fe13675af8
2026-12-02 12:28:52 UTC  CROP  P02 P02_c02.jpg scan_box=1166,147,1374,243 size=700x323
2026-12-02 12:28:52 UTC  CROP  X01 X01_c01.jpg scan_box=1367,82,1589,176 size=700x296 on=G01
2026-12-02 12:29:58 UTC  APPLY  places=12 changed=9 page_sha256=b26a6c843fc6a987b91fad88e47051a63a9bb17d84f7d5c42efe42e82f9bc65e answers_sha256=99cebc255e52a19d84db0e9bc2c683b0f61821437c8f3805070c628f764f5c05 unknown_commands=0
2026-12-02 12:29:59 UTC  DONE  all conditions hold
2026-12-02 12:38:34 UTC  APPLY  places=12 changed=9 page_sha256=b26a6c843fc6a987b91fad88e47051a63a9bb17d84f7d5c42efe42e82f9bc65e answers_sha256=eacd643e6cf5279d48ea0672dac08012bb76dbe2bb5b9358016933d121e8e971 unknown_commands=0
2026-12-02 12:38:34 UTC  DONE  all conditions hold
2026-12-02 12:39:43 UTC  DONE  all conditions hold
```
