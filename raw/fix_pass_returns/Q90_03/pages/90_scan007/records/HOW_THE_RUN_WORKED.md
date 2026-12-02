# How the run worked: Q90_03_90_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_03_90_007

Page: cote 90, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:46 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=50
2026-12-02 12:31:51 UTC  CROP  P04 P04_c01.jpg scan_box=443,1742,499,1804 size=632x700 on=G05
2026-12-02 12:31:51 UTC  CROP  P05 P05_c01.jpg scan_box=197,1732,317,1802 size=700x408 on=G05
2026-12-02 12:31:51 UTC  CROP  P06 P06_c01.jpg scan_box=1243,1684,1388,1745 size=700x294 on=G05
2026-12-02 12:31:51 UTC  CROP  P07 P07_c01.jpg scan_box=961,1686,1203,1745 size=700x171 on=G05
2026-12-02 12:31:52 UTC  CROP  P17 P17_c01.jpg scan_box=684,1476,780,1537 size=700x445 on=G04
2026-12-02 12:31:52 UTC  CROP  P30 P30_c01.jpg scan_box=159,938,362,996 size=700x200 on=G03
2026-12-02 12:31:52 UTC  CROP  P40 P40_c01.jpg scan_box=1109,402,1184,461 size=700x551 on=G01
2026-12-02 12:31:52 UTC  CROP  P45 P45_c01.jpg scan_box=757,327,832,379 size=700x485 on=G01
2026-12-02 12:31:52 UTC  CROP  P46 P46_c01.jpg scan_box=1135,262,1336,328 size=700x230 on=G01
2026-12-02 12:33:00 UTC  CROP  P05 P05_c02.jpg scan_box=1103,1734,1228,1806 size=700x403 on=G05
2026-12-02 12:33:00 UTC  CROP  P06 P06_c02.jpg scan_box=900,1681,961,1741 size=700x689 on=G05
2026-12-02 12:34:04 UTC  READINGS  places=9 letters=9 seen_sha256=53e658f05fd4217e46b4051af439dbf6b1ac270d542873d7b157a18b2f969227
2026-12-02 12:35:10 UTC  CROP  X01 X01_c01.jpg scan_box=96,1462,219,1533 size=700x404 on=G04
2026-12-02 12:36:09 UTC  APPLY  places=9 changed=3 page_sha256=601e35e20bd9faf9bbc795293771e7da40256a8d84ce2347afb7c83ec2fc730e answers_sha256=639e5b323289a8ac2647d8040fe6b77e1ff39c5e2626bfbf9d0854ee6ba4d886 unknown_commands=0
2026-12-02 12:36:09 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
