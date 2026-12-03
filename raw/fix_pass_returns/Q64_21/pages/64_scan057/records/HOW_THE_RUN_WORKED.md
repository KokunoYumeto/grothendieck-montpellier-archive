# How the run worked: Q64_21_64_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_21_64_057

Page: cote 64, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:08 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=7
2026-12-03 15:04:52 UTC  CROP  P01 P01_c01.jpg scan_box=275,90,581,171 size=700x185
2026-12-03 15:04:52 UTC  CROP  P02 P02_c01.jpg scan_box=845,23,920,180 size=334x700
2026-12-03 15:04:52 UTC  CROP  P03 P03_c01.jpg scan_box=484,168,888,254 size=700x149
2026-12-03 15:04:52 UTC  CROP  P06 P06_c01.jpg scan_box=701,442,1230,588 size=700x193
2026-12-03 15:04:52 UTC  CROP  P07 P07_c01.jpg scan_box=993,568,1285,680 size=700x268
2026-12-03 15:04:52 UTC  CROP  P07 P07_c02.jpg scan_box=1438,547,1660,657 size=700x347
2026-12-03 15:05:29 UTC  READINGS  places=5 letters=9 seen_sha256=4084c2b8929fce7d8af1be47b47fa3726fa7e52c77bbd4769656ad359f0d2b57
2026-12-03 15:06:26 UTC  APPLY  places=5 changed=4 page_sha256=2e1d835b5ef5148eceb9a4a39e9deb22beb175b1948ca1c3f2c00f1c4a7d298e answers_sha256=7ec5775172c1e9d69b1970d1184d9727d50fc4c964cb8760b73da69249da1b1f unknown_commands=0
2026-12-03 15:06:26 UTC  DONE  all conditions hold
```
