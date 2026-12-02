# How the run worked: Q12s_06_12_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_06_12_091

Page: cote 12, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:12 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-02 15:57:24 UTC  CROP  P03 P03_c01.jpg scan_box=972,263,1205,360 size=700x291
2026-12-02 15:57:24 UTC  CROP  P04 P04_c01.jpg scan_box=783,497,903,575 size=700x455
2026-12-02 15:57:24 UTC  CROP  P05 P05_c01.jpg scan_box=278,725,713,810 size=700x137
2026-12-02 15:57:24 UTC  CROP  P09 P09_c01.jpg scan_box=623,1038,909,1203 size=700x404
2026-12-02 15:57:24 UTC  CROP  P10 P10_c01.jpg scan_box=566,1418,854,1517 size=700x241
2026-12-02 15:57:24 UTC  CROP  P12 P12_c01.jpg scan_box=745,1486,937,1617 size=700x478
2026-12-02 15:57:25 UTC  CROP  P14 P14_c01.jpg scan_box=278,1877,914,1957 size=700x88
2026-12-02 15:57:25 UTC  CROP  P16 P16_c01.jpg scan_box=1032,1976,1169,2123 size=652x700
2026-12-02 15:57:25 UTC  CROP  P18 P18_c01.jpg scan_box=1097,2061,1269,2137 size=700x309
2026-12-02 15:57:25 UTC  CROP  P20 P20_c01.jpg scan_box=15,434,286,857 size=448x700 on=page.jpg
2026-12-02 15:58:23 UTC  CROP  X01 X01_c01.jpg scan_box=516,233,600,326 size=632x700 on=G01
2026-12-02 15:58:23 UTC  CROP  X02 X02_c01.jpg scan_box=1090,138,1244,235 size=700x441 on=G01
2026-12-02 15:58:57 UTC  READINGS  places=10 letters=12 seen_sha256=ae5dde51a2d92aa41edb8b8176103af3acee0a5cb39febb601c9ed868ef6cc27
2026-12-02 16:01:00 UTC  APPLY  places=10 changed=5 page_sha256=cc27a2a5663b4ce72263ad0088e975fe07c73a06d643478d4e70d535b3c76878 answers_sha256=e7dad0f34e642baa0041848c9b61b786ee657b09e352d12134650afb962f2e57 unknown_commands=0
2026-12-02 16:01:00 UTC  DONE  all conditions hold
```
