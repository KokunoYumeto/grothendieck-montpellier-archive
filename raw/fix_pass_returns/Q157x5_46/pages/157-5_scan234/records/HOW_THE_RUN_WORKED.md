# How the run worked: Q157x5_46_157-5_234

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_46_157-5_234

Page: cote 157-5, scan 234. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P07 (none (G02 x0.63)).

## The log

```
2026-12-03 15:22:18 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=27
2026-12-03 15:23:31 UTC  CROP  P03 P03_c01.jpg scan_box=669,167,792,252 size=700x484
2026-12-03 15:23:32 UTC  CROP  P04 P04_c01.jpg scan_box=1342,303,1521,389 size=700x336
2026-12-03 15:23:33 UTC  CROP  P05 P05_c01.jpg scan_box=268,420,474,544 size=700x421
2026-12-03 15:23:34 UTC  CROP  P08 P08_c01.jpg scan_box=492,575,624,694 size=700x631
2026-12-03 15:23:34 UTC  CROP  P09 P09_c01.jpg scan_box=1405,677,1584,746 size=700x270
2026-12-03 15:23:35 UTC  CROP  P10 P10_c01.jpg scan_box=284,897,701,1049 size=700x255
2026-12-03 15:23:36 UTC  CROP  P14 P14_c01.jpg scan_box=466,1793,585,1908 size=700x676
2026-12-03 15:23:36 UTC  CROP  P15 P15_c01.jpg scan_box=584,1760,714,1883 size=700x662
2026-12-03 15:23:37 UTC  CROP  P16 P16_c01.jpg scan_box=986,1796,1342,1917 size=700x238
2026-12-03 15:23:38 UTC  CROP  P22 P22_c01.jpg scan_box=363,2235,619,2340 size=700x287
2026-12-03 15:23:39 UTC  CROP  P24 P24_c01.jpg scan_box=1272,2178,1569,2290 size=700x264
2026-12-03 15:23:40 UTC  CROP  P28 P28_c01.jpg scan_box=66,1758,518,2171 size=700x640 on=G03
2026-12-03 15:23:40 UTC  CROP  P28 P28_c02.jpg scan_box=61,1973,443,2340 size=700x673 on=G03
2026-12-03 15:25:23 UTC  CROP  P22 P22_c02.jpg scan_box=368,2286,812,2358 size=700x114
2026-12-03 15:25:23 UTC  CROP  P28 P28_c03.jpg scan_box=237,1636,554,2016 size=584x700 on=G03
2026-12-03 15:26:01 UTC  READINGS  places=13 letters=13 seen_sha256=ce1f62e9c258f7b2fff4a2ab4b0a391cb11e2fa17e7a869a153e2e889302cc6c
2026-12-03 15:27:46 UTC  CROP  P24 P24_c02.jpg scan_box=701,2282,1134,2355 size=700x118
2026-12-03 15:27:47 UTC  CROP  X01 X01_c01.jpg scan_box=1507,1370,1655,1480 size=700x520 on=G03
2026-12-03 15:32:22 UTC  APPLY  places=13 changed=12 page_sha256=57fc9b5dd218ebc93fcb2ad94aad33cd696b38d352bfcb4e455a317f111a2f40 answers_sha256=d36071e0391e05bcdea28a70b6bca7732443abb8a29ac86d31dea25001b0a648 unknown_commands=0
2026-12-03 15:32:22 UTC  DONE  all conditions hold
2026-12-03 15:35:32 UTC  DONE  all conditions hold
```
