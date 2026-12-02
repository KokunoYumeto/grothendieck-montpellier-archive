# How the run worked: Q97_02_97_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_02_97_016

Page: cote 97, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 19:34:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:26:03 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-02 19:27:26 UTC  CROP  P01 P01_c01.jpg scan_box=171,232,317,534 size=338x700 on=page.jpg
2026-12-02 19:27:26 UTC  CROP  P01 P01_c02.jpg scan_box=194,598,843,744 size=700x157 on=page.jpg
2026-12-02 19:27:27 UTC  CROP  P02 P02_c01.jpg scan_box=615,989,758,1086 size=700x475
2026-12-02 19:27:27 UTC  CROP  P02 P02_c02.jpg scan_box=1275,960,1678,1075 size=700x200
2026-12-02 19:27:27 UTC  CROP  P05 P05_c01.jpg scan_box=984,1553,1298,1657 size=700x232
2026-12-02 19:27:28 UTC  CROP  P06 P06_c01.jpg scan_box=1308,1548,1413,1618 size=700x467
2026-12-02 19:27:28 UTC  CROP  P07 P07_c01.jpg scan_box=1518,1536,1661,1607 size=700x348
2026-12-02 19:27:28 UTC  CROP  P08 P08_c01.jpg scan_box=280,1716,428,1802 size=700x407
2026-12-02 19:27:29 UTC  CROP  P09 P09_c01.jpg scan_box=657,1689,852,1783 size=700x337
2026-12-02 19:27:29 UTC  CROP  P11 P11_c01.jpg scan_box=1102,1909,1568,2014 size=700x158 on=G03
2026-12-02 19:27:30 UTC  CROP  P13 P13_c01.jpg scan_box=987,312,1564,542 size=700x279
2026-12-02 19:27:30 UTC  CROP  P13 P13_c02.jpg scan_box=15,2067,137,2147 size=700x459
2026-12-02 19:28:36 UTC  CROP  P02 P02_c03.jpg scan_box=976,998,1103,1091 size=700x513
2026-12-02 19:29:45 UTC  READINGS  places=9 letters=18 seen_sha256=65d10fdf6d2dd70b973aebe31f3bd8ef73e9267a036ee3284f601fdf096c38c6
2026-12-02 19:31:26 UTC  CROP  P01 P01_c03.jpg scan_box=533,267,642,333 size=700x424
2026-12-02 19:34:16 UTC  APPLY  places=9 changed=3 page_sha256=f73703fc9fa0a4b9f6d55e21c1a0ddc2f5aefdb460b8ae8a64fe160e9f198ab6 answers_sha256=01d63e3bde340950cfdff19b98c94b6914b1c7fef2cdaabe46e16b82e7a9c927 unknown_commands=0
2026-12-02 19:34:17 UTC  DONE  all conditions hold
```
