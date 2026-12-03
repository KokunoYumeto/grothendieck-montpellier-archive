# How the run worked: Q157x1_15_157-1_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_15_157-1_074

Page: cote 157-1, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 16:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:23:57 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=10
2026-12-03 16:25:33 UTC  CROP  P01 P01_c01.jpg scan_box=305,82,527,316 size=664x700
2026-12-03 16:25:34 UTC  CROP  P01 P01_c02.jpg scan_box=511,97,811,284 size=700x436
2026-12-03 16:25:34 UTC  CROP  P02 P02_c01.jpg scan_box=1138,601,1324,657 size=700x211
2026-12-03 16:25:34 UTC  CROP  P03 P03_c01.jpg scan_box=598,697,951,797 size=700x198
2026-12-03 16:25:34 UTC  CROP  P06 P06_c01.jpg scan_box=531,1646,780,1765 size=700x335
2026-12-03 16:25:34 UTC  CROP  P06 P06_c02.jpg scan_box=776,1631,1142,1755 size=700x237
2026-12-03 16:25:34 UTC  CROP  P07 P07_c01.jpg scan_box=1094,1689,1453,1780 size=700x177
2026-12-03 16:25:35 UTC  CROP  P10 P10_c01.jpg scan_box=699,1976,898,2087 size=700x390
2026-12-03 16:25:35 UTC  CROP  P10 P10_c02.jpg scan_box=1024,1965,1367,2080 size=700x235
2026-12-03 16:25:35 UTC  CROP  P11 P11_c01.jpg scan_box=35,1837,292,2049 size=700x577 on=G06
2026-12-03 16:25:35 UTC  CROP  P11 P11_c02.jpg scan_box=97,1967,717,2314 size=700x392 on=G06
2026-12-03 16:27:41 UTC  READINGS  places=7 letters=7 seen_sha256=3970a11100ee91bd4060b1e5edaf080b6c7b785e78d38c1d472541296efdb70f
2026-12-03 16:29:38 UTC  CROP  X01 X01_c01.jpg scan_box=766,1776,944,1836 size=700x236 on=G05
2026-12-03 16:31:37 UTC  APPLY  places=7 changed=8 page_sha256=85bffcce4c30bb8ec723d6ce0c5a8ef42d8143a652dcd18784b341211f65b4f5 answers_sha256=057ce47321ccc15f5c3816c1639073cd90cf7785e72097d83544efec8d4308e9 unknown_commands=0
2026-12-03 16:31:37 UTC  DONE  all conditions hold
2026-12-03 16:46:00 UTC  DONE  all conditions hold
```
