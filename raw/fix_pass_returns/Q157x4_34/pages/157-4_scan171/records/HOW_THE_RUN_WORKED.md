# How the run worked: Q157x4_34_157-4_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_34_157-4_171

Page: cote 157-4, scan 171. Written by tools/done.py from out/progress.log, 2026-12-03 17:29:47 UTC.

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
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:22:15 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=19
2026-12-03 17:23:21 UTC  CROP  P01 P01_c01.jpg scan_box=976,232,1192,305 size=700x237
2026-12-03 17:23:21 UTC  CROP  P02 P02_c01.jpg scan_box=452,402,600,489 size=700x411
2026-12-03 17:23:22 UTC  CROP  P03 P03_c01.jpg scan_box=855,369,999,451 size=700x399
2026-12-03 17:23:22 UTC  CROP  P04 P04_c01.jpg scan_box=987,363,1102,440 size=700x469
2026-12-03 17:23:22 UTC  CROP  P07 P07_c01.jpg scan_box=179,614,256,729 size=469x700
2026-12-03 17:23:22 UTC  CROP  P08 P08_c01.jpg scan_box=1086,482,1579,633 size=700x214
2026-12-03 17:23:22 UTC  CROP  P12 P12_c01.jpg scan_box=541,999,827,1101 size=700x250
2026-12-03 17:23:22 UTC  CROP  P13 P13_c01.jpg scan_box=237,1334,480,1433 size=700x285
2026-12-03 17:23:23 UTC  CROP  P16 P16_c01.jpg scan_box=612,1969,879,2091 size=700x320
2026-12-03 17:23:23 UTC  CROP  P20 P20_c01.jpg scan_box=21,1558,297,1974 size=464x700 on=G03
2026-12-03 17:25:01 UTC  CROP  P12 P12_c02.jpg scan_box=672,839,756,918 size=700x658
2026-12-03 17:25:01 UTC  CROP  P20 P20_c02.jpg scan_box=56,1563,329,1829 size=700x682 on=G03
2026-12-03 17:25:48 UTC  READINGS  places=10 letters=10 seen_sha256=5e6eb8a4eaeb1d8231e02312f704fce916805b7e821317e6bec44a588dc68e9b
2026-12-03 17:29:47 UTC  APPLY  places=10 changed=9 page_sha256=c7d137c6f9717108600240ef1e20af8acca69ad5a098ac83c243b65985be905d answers_sha256=7e55420d617936792efe7ec9363301396bccb7a1de394b4a98282b70c4920748 unknown_commands=0
2026-12-03 17:29:47 UTC  DONE  all conditions hold
```
