# How the run worked: Q157x2_27_157-2_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_27_157-2_133

Page: cote 157-2, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:52 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=23
2026-12-03 15:15:52 UTC  CROP  P01 P01_c01.jpg scan_box=912,55,1055,140 size=700x416
2026-12-03 15:15:52 UTC  CROP  P02 P02_c01.jpg scan_box=512,220,859,301 size=700x163
2026-12-03 15:15:53 UTC  CROP  P02 P02_c02.jpg scan_box=925,346,1048,420 size=700x421
2026-12-03 15:15:53 UTC  CROP  P03 P03_c01.jpg scan_box=664,466,792,556 size=700x492
2026-12-03 15:15:53 UTC  CROP  P03 P03_c02.jpg scan_box=784,599,944,676 size=700x337
2026-12-03 15:15:53 UTC  CROP  P05 P05_c01.jpg scan_box=1445,696,1610,784 size=700x373
2026-12-03 15:15:54 UTC  CROP  P10 P10_c01.jpg scan_box=336,1189,808,1266 size=700x114
2026-12-03 15:15:54 UTC  CROP  P12 P12_c01.jpg scan_box=1489,1314,1650,1397 size=700x361
2026-12-03 15:15:54 UTC  CROP  P14 P14_c01.jpg scan_box=488,1442,1237,1506 size=700x60
2026-12-03 15:15:54 UTC  CROP  P15 P15_c01.jpg scan_box=1083,1472,1633,1568 size=700x122
2026-12-03 15:15:55 UTC  CROP  P16 P16_c01.jpg scan_box=715,1535,863,1611 size=700x359
2026-12-03 15:15:55 UTC  CROP  P18 P18_c01.jpg scan_box=258,1883,1122,1965 size=700x66
2026-12-03 15:15:55 UTC  CROP  P19 P19_c01.jpg scan_box=999,1979,1209,2046 size=700x223
2026-12-03 15:15:55 UTC  CROP  P20 P20_c01.jpg scan_box=857,2059,1076,2126 size=700x214
2026-12-03 15:16:34 UTC  CROP  P10 P10_c02.jpg scan_box=805,1189,1327,1284 size=700x127 on=G04
2026-12-03 15:17:42 UTC  READINGS  places=12 letters=12 seen_sha256=29ff6a0fb2bf912d086ed5daa91aeae38fdf1414a499e205b5b4c06c7f159bfd
2026-12-03 15:20:52 UTC  APPLY  places=12 changed=9 page_sha256=a2576098cddc0b568dfc186cd9421c71e3517715126a6dd41d525b8f4463ab92 answers_sha256=1e3fb5eec51f2ee89ffb9a828c8559eb4b778d4fbbdb38e9036524238ecb65f3 unknown_commands=0
2026-12-03 15:20:53 UTC  DONE  all conditions hold
```
