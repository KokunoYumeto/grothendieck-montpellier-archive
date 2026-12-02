# How the run worked: Q59_01_59_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_01_59_013

Page: cote 59, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:56 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=15
2026-12-02 09:21:56 UTC  CROP  P01 P01_c01.jpg scan_box=1049,90,1157,153 size=700x408
2026-12-02 09:21:56 UTC  CROP  P04 P04_c01.jpg scan_box=591,450,766,522 size=700x288
2026-12-02 09:21:56 UTC  CROP  P05 P05_c01.jpg scan_box=511,592,842,714 size=700x258
2026-12-02 09:21:56 UTC  CROP  P05 P05_c02.jpg scan_box=1332,587,1658,678 size=700x195
2026-12-02 09:21:56 UTC  CROP  P06 P06_c01.jpg scan_box=497,782,782,904 size=700x300
2026-12-02 09:21:56 UTC  CROP  P06 P06_c02.jpg scan_box=1319,759,1629,851 size=700x208
2026-12-02 09:21:57 UTC  CROP  P07 P07_c01.jpg scan_box=251,910,383,1019 size=700x578
2026-12-02 09:21:57 UTC  CROP  P08 P08_c01.jpg scan_box=834,897,1100,983 size=700x226
2026-12-02 09:21:57 UTC  CROP  P12 P12_c01.jpg scan_box=541,1166,965,1307 size=700x233
2026-12-02 09:21:57 UTC  CROP  P12 P12_c02.jpg scan_box=1386,1128,1655,1217 size=700x232
2026-12-02 09:21:57 UTC  CROP  P13 P13_c01.jpg scan_box=552,1377,924,1521 size=700x271
2026-12-02 09:21:57 UTC  CROP  P13 P13_c02.jpg scan_box=1276,1338,1577,1445 size=700x249
2026-12-02 09:21:57 UTC  CROP  P14 P14_c01.jpg scan_box=1005,1515,1322,1626 size=700x245
2026-12-02 09:21:58 UTC  CROP  P15 P15_c01.jpg scan_box=733,1775,1364,1977 size=700x224 on=page.jpg
2026-12-02 09:21:58 UTC  CROP  P16 P16_c01.jpg scan_box=16,811,495,1209 size=700x582
2026-12-02 09:21:58 UTC  CROP  P17 P17_c01.jpg scan_box=11,1260,283,1457 size=700x507
2026-12-02 09:21:58 UTC  CROP  P18 P18_c01.jpg scan_box=14,1430,321,1850 size=512x700
2026-12-02 09:21:58 UTC  CROP  P18 P18_c02.jpg scan_box=14,1772,346,2108 size=692x700
2026-12-02 09:21:58 UTC  CROP  X01 X01_c01.jpg scan_box=638,920,785,990 size=700x333 on=G02
2026-12-02 09:22:56 UTC  READINGS  places=13 letters=25 seen_sha256=4182e85b4bae5ff9daa11102ca8abad0fb08a92cf317a135e85961bf50bbbe74
2026-12-02 09:24:43 UTC  APPLY  places=13 changed=3 page_sha256=bcda738758f586a746047c4b101ed300c0fae2afd473400a41325dabe99a3b0b answers_sha256=67b6e1f036725f21e9025a33f247f8937f5f4dc99566ac198fe4da915ec9d8b3 unknown_commands=0
2026-12-02 09:24:44 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  APPLY  places=13 changed=3 page_sha256=2c03d9951ccb183da2a180a66f78e688f5bed8b0e261749e2a59e5d6b428d24c answers_sha256=b80f3992cb662a0015e8168a58eed51f11ef3da64fc0cee4bed4840fcfebac11 unknown_commands=0
2026-12-02 09:42:02 UTC  DONE  all conditions hold
2026-12-02 09:46:33 UTC  DONE  all conditions hold
2026-12-02 09:50:03 UTC  DONE  all conditions hold
```
