# How the run worked: Q157x3_24_157-3_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_24_157-3_118

Page: cote 157-3, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:00:33 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=28
2026-12-03 17:01:29 UTC  CROP  P01 P01_c01.jpg scan_box=553,308,1017,409 size=700x152
2026-12-03 17:01:29 UTC  CROP  P01 P01_c02.jpg scan_box=554,533,1078,646 size=700x151
2026-12-03 17:01:29 UTC  CROP  P02 P02_c01.jpg scan_box=632,822,937,919 size=700x223
2026-12-03 17:01:30 UTC  CROP  P04 P04_c01.jpg scan_box=1111,905,1550,995 size=700x144
2026-12-03 17:01:30 UTC  CROP  P05 P05_c01.jpg scan_box=355,1027,948,1151 size=700x146
2026-12-03 17:01:31 UTC  CROP  P09 P09_c01.jpg scan_box=268,1347,495,1448 size=700x311
2026-12-03 17:01:31 UTC  CROP  P13 P13_c01.jpg scan_box=217,1566,392,1648 size=700x328
2026-12-03 17:01:31 UTC  CROP  P15 P15_c01.jpg scan_box=1330,1535,1453,1609 size=700x421
2026-12-03 17:01:31 UTC  CROP  P17 P17_c01.jpg scan_box=445,1615,564,1719 size=700x612
2026-12-03 17:01:32 UTC  CROP  P20 P20_c01.jpg scan_box=1008,1614,1288,1696 size=700x205
2026-12-03 17:01:32 UTC  CROP  P22 P22_c01.jpg scan_box=91,1821,482,1980 size=700x285 on=page.jpg
2026-12-03 17:01:32 UTC  CROP  P22 P22_c02.jpg scan_box=87,1920,482,2271 size=700x622 on=page.jpg
2026-12-03 17:02:04 UTC  CROP  P01 P01_c03.jpg scan_box=228,477,312,552 size=700x625
2026-12-03 17:03:02 UTC  READINGS  places=10 letters=10 seen_sha256=89e1c24fcb2a77ec162a25509690dc533510997e9407f97d09892b0a419523e8
2026-12-03 17:04:28 UTC  CROP  X01 X01_c01.jpg scan_box=626,825,759,922 size=700x511 on=G01
2026-12-03 17:05:08 UTC  APPLY  places=10 changed=8 page_sha256=2183e71c52b88276f324155cf75b988ef32e683afa5ac294f9fc62d0bdd378e7 answers_sha256=59a950d420e5ee8ff68d9fd2ba73abdafd2c5c94bf5fe9471086aadfc5c9abac unknown_commands=0
2026-12-03 17:05:08 UTC  DONE  all conditions hold
```
