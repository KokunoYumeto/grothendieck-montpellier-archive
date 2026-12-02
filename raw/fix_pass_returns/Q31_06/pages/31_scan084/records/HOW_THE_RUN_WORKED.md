# How the run worked: Q31_06_31_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_06_31_084

Page: cote 31, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:32 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-02 12:37:42 UTC  CROP  P01 P01_c01.jpg scan_box=764,1811,1238,1869 size=700x86 on=G05
2026-12-02 12:37:42 UTC  CROP  P01 P01_c02.jpg scan_box=538,1731,1072,1806 size=700x98 on=G05
2026-12-02 12:37:43 UTC  CROP  P02 P02_c01.jpg scan_box=1319,1664,1477,1742 size=700x346 on=G05
2026-12-02 12:37:43 UTC  CROP  P03 P03_c01.jpg scan_box=697,1362,891,1431 size=700x249 on=G04
2026-12-02 12:37:43 UTC  CROP  P03 P03_c02.jpg scan_box=647,1147,1131,1222 size=700x108 on=G03
2026-12-02 12:37:43 UTC  CROP  P04 P04_c01.jpg scan_box=23,1013,250,1088 size=700x231 on=G03
2026-12-02 12:37:44 UTC  CROP  P05 P05_c01.jpg scan_box=630,774,947,853 size=700x174 on=G02
2026-12-02 12:37:44 UTC  CROP  P06 P06_c01.jpg scan_box=76,544,320,693 size=700x427 on=G02
2026-12-02 12:37:44 UTC  CROP  P06 P06_c02.jpg scan_box=1178,332,1473,467 size=700x320 on=G01
2026-12-02 12:37:44 UTC  CROP  P06 P06_c03.jpg scan_box=63,265,302,336 size=700x208 on=G01
2026-12-02 12:37:45 UTC  CROP  P07 P07_c01.jpg scan_box=560,185,1128,244 size=700x73 on=G01
2026-12-02 12:38:22 UTC  CROP  P03 P03_c03.jpg scan_box=1132,1360,1482,1436 size=700x152 on=G04
2026-12-02 12:39:37 UTC  READINGS  places=7 letters=14 seen_sha256=08c7ff40ee6a27f94e6a71cdf942235b8aad81de51cab10eb54d26ff4cf99255
2026-12-02 12:42:23 UTC  APPLY  places=7 changed=3 page_sha256=502326633eb6a6713df36d493c1651c4e4bb02b0e18480f1573cc47e53ac353b answers_sha256=b3ed0a85aafd0b67440fc586dbe6be9f4467cd4318153e27f9c201de825a6f5a unknown_commands=0
2026-12-02 12:42:23 UTC  DONE  all conditions hold
2026-12-02 13:03:30 UTC  DONE  all conditions hold
```
