# How the run worked: Q157x2_85_157-2_427

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_85_157-2_427

Page: cote 157-2, scan 427. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:49 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-03 18:30:16 UTC  CROP  P03 P03_c01.jpg scan_box=1069,309,1224,404 size=700x429
2026-12-03 18:30:17 UTC  CROP  P06 P06_c01.jpg scan_box=610,636,739,736 size=700x543
2026-12-03 18:30:17 UTC  CROP  P07 P07_c01.jpg scan_box=522,762,631,841 size=700x507
2026-12-03 18:30:17 UTC  CROP  P08 P08_c01.jpg scan_box=404,923,577,1080 size=700x635
2026-12-03 18:30:17 UTC  CROP  P08 P08_c02.jpg scan_box=701,893,1014,1031 size=700x309
2026-12-03 18:30:17 UTC  CROP  P08 P08_c03.jpg scan_box=1031,1155,1151,1277 size=689x700
2026-12-03 18:30:17 UTC  CROP  P09 P09_c01.jpg scan_box=226,1287,312,1345 size=700x472
2026-12-03 18:30:18 UTC  CROP  P11 P11_c01.jpg scan_box=679,1549,841,1640 size=700x393
2026-12-03 18:30:18 UTC  CROP  P15 P15_c01.jpg scan_box=624,2056,886,2153 size=700x259
2026-12-03 18:30:18 UTC  CROP  P16 P16_c01.jpg scan_box=1137,2098,1635,2195 size=700x136
2026-12-03 18:31:28 UTC  READINGS  places=8 letters=8 seen_sha256=106ee518572a41556201418a5721c4e005fb3d46035851233f5a0ac8baed8591
2026-12-03 18:34:06 UTC  CROP  X01 X01_c01.jpg scan_box=1133,440,1198,491 size=700x549 on=G01
2026-12-03 18:35:23 UTC  APPLY  places=8 changed=9 page_sha256=51d26d21d9687229c7163663106be5fd663eb2630509e12c51afff0492da5b7e answers_sha256=84477eb64b8a1e0312d61e4da5f348da4b93a05913931c5b6399871c84799ee5 unknown_commands=0
2026-12-03 18:35:23 UTC  DONE  all conditions hold
2026-12-03 18:35:45 UTC  DONE  all conditions hold
```
