# How the run worked: Q57_38_57_281

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_38_57_281

Page: cote 57, scan 281. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:47 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=19
2026-12-03 20:39:12 UTC  CROP  P03 P03_c01.jpg scan_box=299,268,742,346 size=700x123
2026-12-03 20:39:12 UTC  CROP  P07 P07_c01.jpg scan_box=1082,372,1255,501 size=700x522
2026-12-03 20:39:12 UTC  CROP  P07 P07_c02.jpg scan_box=1373,395,1622,495 size=700x281
2026-12-03 20:39:12 UTC  CROP  P08 P08_c01.jpg scan_box=1088,499,1269,597 size=700x379
2026-12-03 20:39:12 UTC  CROP  P09 P09_c01.jpg scan_box=24,551,369,812 size=700x530
2026-12-03 20:39:12 UTC  CROP  P09 P09_c02.jpg scan_box=624,564,1102,630 size=700x97
2026-12-03 20:39:12 UTC  CROP  P09 P09_c03.jpg scan_box=1112,559,1657,648 size=700x114
2026-12-03 20:39:12 UTC  CROP  P10 P10_c01.jpg scan_box=287,598,509,682 size=700x265
2026-12-03 20:39:12 UTC  CROP  P15 P15_c01.jpg scan_box=1434,827,1604,900 size=700x301
2026-12-03 20:39:12 UTC  CROP  P17 P17_c01.jpg scan_box=1453,1010,1634,1114 size=700x402
2026-12-03 20:39:12 UTC  CROP  P18 P18_c01.jpg scan_box=814,1117,1086,1198 size=700x208
2026-12-03 20:39:12 UTC  CROP  P19 P19_c01.jpg scan_box=332,1204,816,1284 size=700x116
2026-12-03 20:39:13 UTC  CROP  P20 P20_c01.jpg scan_box=0,1994,194,2158 size=700x592
2026-12-03 20:39:32 UTC  READINGS  places=10 letters=19 seen_sha256=a7e940b639086f9d5426b4bcbcb5bf2d911baffb21b498b41a315aef6ad6d539
2026-12-03 20:40:11 UTC  APPLY  places=10 changed=3 page_sha256=d6c95d3d22c8bce563d4be2bfa5459b4be28c4ca69eeef7e99e26c3f3f033f93 answers_sha256=30e82a4d29296c1d99fccabc03190a365cc632059e3e9b7b0021539e9d79b281 unknown_commands=0
2026-12-03 20:40:11 UTC  DONE  all conditions hold
2026-12-03 20:48:10 UTC  DONE  all conditions hold
```
