# How the run worked: Q157x5a_24_157-5_647

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_24_157-5_647

Page: cote 157-5, scan 647. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:16 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=17
2026-12-03 17:11:19 UTC  CROP  P02 P02_c01.jpg scan_box=1552,361,1668,450 size=700x537
2026-12-03 17:11:19 UTC  CROP  P02 P02_c02.jpg scan_box=278,486,478,587 size=700x354
2026-12-03 17:11:20 UTC  CROP  P03 P03_c01.jpg scan_box=1474,426,1570,516 size=700x656
2026-12-03 17:11:20 UTC  CROP  P06 P06_c01.jpg scan_box=760,613,1188,721 size=700x177
2026-12-03 17:11:21 UTC  CROP  P11 P11_c01.jpg scan_box=321,1411,550,1586 size=700x535
2026-12-03 17:11:21 UTC  CROP  P12 P12_c01.jpg scan_box=479,1435,810,1539 size=700x220
2026-12-03 17:11:22 UTC  CROP  P15 P15_c01.jpg scan_box=500,1569,638,1663 size=700x477
2026-12-03 17:11:22 UTC  CROP  P16 P16_c01.jpg scan_box=1233,1697,1429,1797 size=700x357
2026-12-03 17:11:23 UTC  CROP  P16 P16_c02.jpg scan_box=1432,1675,1640,1778 size=700x347
2026-12-03 17:11:23 UTC  CROP  P17 P17_c01.jpg scan_box=957,1794,1143,1925 size=700x493
2026-12-03 17:12:49 UTC  CROP  P12 P12_c02.jpg scan_box=663,1438,804,1512 size=700x367
2026-12-03 17:13:19 UTC  READINGS  places=8 letters=8 seen_sha256=3a821f5857f25c8fc0ece0e9d38c2abe8b631f9dc182db4a82d3812f2f88db7c
2026-12-03 17:15:13 UTC  APPLY  places=8 changed=6 page_sha256=2cf01be44ebc357f2bb0fe00a84d989a5c9cf3013b11db3ffd648b807cd0da8b answers_sha256=cc9c82676d7d64e847fbfe67449ca79c974495127e1983487b1c0dc914564727 unknown_commands=0
2026-12-03 17:15:13 UTC  DONE  all conditions hold
```
