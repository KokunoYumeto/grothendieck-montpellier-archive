# How the run worked: Q157x4_66_157-4_330

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_66_157-4_330

Page: cote 157-4, scan 330. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:31 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=19
2026-12-03 15:45:19 UTC  CROP  P02 P02_c01.jpg scan_box=932,126,1038,193 size=700x442
2026-12-03 15:45:19 UTC  CROP  P04 P04_c01.jpg scan_box=1067,193,1149,314 size=474x700
2026-12-03 15:45:19 UTC  CROP  P05 P05_c01.jpg scan_box=411,293,620,388 size=700x318
2026-12-03 15:45:20 UTC  CROP  P10 P10_c01.jpg scan_box=1222,615,1477,713 size=700x269
2026-12-03 15:45:20 UTC  CROP  P13 P13_c01.jpg scan_box=1275,751,1496,990 size=647x700
2026-12-03 15:45:20 UTC  CROP  P15 P15_c01.jpg scan_box=622,1286,1148,1398 size=700x149
2026-12-03 15:45:20 UTC  CROP  P16 P16_c01.jpg scan_box=1188,1375,1483,1491 size=700x275
2026-12-03 15:45:21 UTC  CROP  P17 P17_c01.jpg scan_box=905,1511,1083,1630 size=700x468
2026-12-03 15:45:21 UTC  CROP  P19 P19_c01.jpg scan_box=634,2176,866,2308 size=700x398
2026-12-03 15:45:21 UTC  CROP  P19 P19_c02.jpg scan_box=860,2148,1120,2308 size=700x431
2026-12-03 15:46:37 UTC  READINGS  places=9 letters=9 seen_sha256=665848c472329e381e850ea6b27a958a322c69f9ffbd470aad44da35f1a4aaba
2026-12-03 15:47:16 UTC  CROP  X01 X01_c01.jpg scan_box=537,1689,1203,1953 size=700x277 on=page.jpg
2026-12-03 15:47:59 UTC  APPLY  places=9 changed=6 page_sha256=03315105fcff6675de8cd60dcb139b83446d169062e9756089e9cf77633803b3 answers_sha256=1b7b670fad47eb1abd5d15779b476ebfe38be88170d72ee2f5e55dd491e1825e unknown_commands=0
2026-12-03 15:47:59 UTC  DONE  all conditions hold
```
