# How the run worked: Q157x4_06_157-4_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_06_157-4_027

Page: cote 157-4, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:08:36 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=20
2026-12-03 20:09:02 UTC  CROP  P07 P07_c01.jpg scan_box=569,523,1126,593 size=700x88
2026-12-03 20:09:02 UTC  CROP  P08 P08_c01.jpg scan_box=1177,502,1679,618 size=700x162
2026-12-03 20:09:02 UTC  CROP  P13 P13_c01.jpg scan_box=461,1370,1087,1510 size=700x157
2026-12-03 20:09:02 UTC  CROP  P15 P15_c01.jpg scan_box=595,1495,1131,1634 size=700x182
2026-12-03 20:09:03 UTC  CROP  P17 P17_c01.jpg scan_box=0,1401,562,1952 size=700x686 on=page.jpg
2026-12-03 20:09:03 UTC  CROP  P19 P19_c01.jpg scan_box=278,1879,776,1987 size=700x152
2026-12-03 20:09:03 UTC  CROP  P20 P20_c01.jpg scan_box=695,2014,1282,2160 size=700x174
2026-12-03 20:09:03 UTC  CROP  P20 P20_c02.jpg scan_box=1270,2050,1668,2185 size=700x237
2026-12-03 20:09:20 UTC  READINGS  places=6 letters=6 seen_sha256=3c900ca708827cdf1f430042fb9779b7a91f2e1617b957c01d2e3aeecaaf3571
2026-12-03 20:10:15 UTC  APPLY  places=6 changed=2 page_sha256=7c799f4f304ccf307a0cea3da195c9b4ccbdf386dc0f3dc3528acb41bda1990b answers_sha256=43a2a4813718f636738c9e0bee84c7a7b41e9c483f62ca24146b77030f4ec784 unknown_commands=0
2026-12-03 20:10:15 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  DONE  all conditions hold
```
