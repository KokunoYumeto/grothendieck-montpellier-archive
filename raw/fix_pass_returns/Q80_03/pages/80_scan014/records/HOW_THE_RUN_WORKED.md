# How the run worked: Q80_03_80_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_03_80_014

Page: cote 80, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:18 UTC  PLACES  places=16 pictures=1 his=0 placed_by_map=0
2026-12-02 11:38:03 UTC  CROP  P01 P01_c01.jpg scan_box=305,152,362,204 size=700x639 on=page.jpg
2026-12-02 11:38:03 UTC  CROP  P02 P02_c01.jpg scan_box=461,133,518,187 size=700x663 on=page.jpg
2026-12-02 11:38:03 UTC  CROP  P03 P03_c01.jpg scan_box=554,617,600,699 size=393x700 on=page.jpg
2026-12-02 11:38:04 UTC  CROP  P04 P04_c01.jpg scan_box=588,611,634,674 size=511x700 on=page.jpg
2026-12-02 11:38:04 UTC  CROP  P05 P05_c01.jpg scan_box=614,634,668,685 size=700x661 on=page.jpg
2026-12-02 11:38:04 UTC  CROP  P07 P07_c01.jpg scan_box=665,690,796,790 size=700x534 on=page.jpg
2026-12-02 11:38:04 UTC  CROP  P08 P08_c01.jpg scan_box=574,736,620,796 size=537x700 on=page.jpg
2026-12-02 11:38:04 UTC  CROP  P09 P09_c01.jpg scan_box=747,801,801,858 size=663x700 on=page.jpg
2026-12-02 11:38:05 UTC  CROP  P10 P10_c01.jpg scan_box=676,832,736,892 size=700x700 on=page.jpg
2026-12-02 11:38:05 UTC  CROP  P12 P12_c01.jpg scan_box=571,843,691,920 size=700x449 on=page.jpg
2026-12-02 11:38:05 UTC  CROP  P14 P14_c01.jpg scan_box=738,852,818,926 size=700x648 on=page.jpg
2026-12-02 11:38:05 UTC  CROP  P16 P16_c01.jpg scan_box=874,869,949,934 size=700x607 on=page.jpg
2026-12-02 11:38:05 UTC  CROP  P17 P17_c01.jpg scan_box=566,999,623,1076 size=518x700 on=page.jpg
2026-12-02 11:38:06 UTC  CROP  P19 P19_c01.jpg scan_box=150,855,232,917 size=700x529 on=page.jpg
2026-12-02 11:38:06 UTC  CROP  P20 P20_c01.jpg scan_box=656,155,733,258 size=523x700 on=page.jpg
2026-12-02 11:38:06 UTC  CROP  P21 P21_c01.jpg scan_box=1124,552,1305,657 size=700x406 on=page.jpg
2026-12-02 11:38:06 UTC  CROP  P21 P21_c02.jpg scan_box=1124,648,1563,776 size=700x204 on=page.jpg
2026-12-02 11:38:46 UTC  READINGS  places=16 letters=32 seen_sha256=f528f8c9f0d57dd2ac5d041893e92f9dbfacd5e00ae5ad4ab028c108f3f7b6a7
2026-12-02 11:39:04 UTC  CROP  P04 P04_c02.jpg scan_box=532,467,640,680 size=355x700 on=page.jpg
2026-12-02 11:39:04 UTC  CROP  P03 P03_c02.jpg scan_box=537,614,691,779 size=653x700 on=page.jpg
2026-12-02 11:40:42 UTC  APPLY  places=16 changed=4 page_sha256=42ab93de719c7e6a45c4117d132cf154ce3ee853fa7330b9f867f061f1747d95 answers_sha256=5412b1de13bfb37a51d2f63ab4a99ab8d01c10f995fd2e334d89131e12213ad9 unknown_commands=0
2026-12-02 11:40:42 UTC  DONE  all conditions hold
2026-12-02 12:10:52 UTC  DONE  all conditions hold
```
