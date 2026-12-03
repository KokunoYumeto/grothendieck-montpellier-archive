# How the run worked: Q157x5a_02_157-5_537

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_02_157-5_537

Page: cote 157-5, scan 537. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:35 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=16
2026-12-03 18:21:05 UTC  CROP  P09 P09_c01.jpg scan_box=542,927,784,1116 size=700x547
2026-12-03 18:21:05 UTC  CROP  P09 P09_c02.jpg scan_box=791,888,1126,1059 size=700x357
2026-12-03 18:21:05 UTC  CROP  P11 P11_c01.jpg scan_box=860,1363,1190,1557 size=700x412
2026-12-03 18:21:05 UTC  CROP  P11 P11_c02.jpg scan_box=1227,1352,1625,1572 size=700x387
2026-12-03 18:21:06 UTC  CROP  P13 P13_c01.jpg scan_box=837,2090,1284,2220 size=700x204
2026-12-03 18:21:06 UTC  CROP  P13 P13_c02.jpg scan_box=608,2121,880,2275 size=700x396
2026-12-03 18:21:06 UTC  CROP  P16 P16_c01.jpg scan_box=1200,2210,1322,2285 size=700x430
2026-12-03 18:22:13 UTC  READINGS  places=4 letters=4 seen_sha256=fc4df38dbfa6f8d19088b920097d5cbe2faec8a14898ac66ca24aff233b6ebee
2026-12-03 18:23:08 UTC  CROP  P14 P14_c01.jpg scan_box=495,2262,756,2340 size=700x209 on=G05
2026-12-03 18:23:08 UTC  CROP  X01 X01_c01.jpg scan_box=973,2249,1086,2324 size=700x465 on=G05
2026-12-03 18:23:39 UTC  APPLY  places=4 changed=4 page_sha256=c2d78cd8626dff219e08bf154eb038df32b7dfbb47ed3b681d581c09e9496a83 answers_sha256=a2a95540ef783a7b7ab81c89e6fbe3af18b808db8c5365807c65c85e01ed5035 unknown_commands=0
2026-12-03 18:23:39 UTC  DONE  all conditions hold
```
