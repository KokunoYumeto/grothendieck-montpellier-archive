# How the run worked: Q57_02_57_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_02_57_029

Page: cote 57, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 14:44:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:20 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=16
2026-12-03 14:40:10 UTC  CROP  P01 P01_c01.jpg scan_box=298,76,555,152 size=700x207
2026-12-03 14:40:10 UTC  CROP  P02 P02_c01.jpg scan_box=725,76,808,151 size=700x633
2026-12-03 14:40:11 UTC  CROP  P03 P03_c01.jpg scan_box=1133,211,1707,316 size=700x128
2026-12-03 14:40:11 UTC  CROP  P04 P04_c01.jpg scan_box=824,507,1312,568 size=700x88
2026-12-03 14:40:11 UTC  CROP  P05 P05_c01.jpg scan_box=1117,526,1726,609 size=700x95
2026-12-03 14:40:11 UTC  CROP  P08 P08_c01.jpg scan_box=354,773,628,849 size=700x194
2026-12-03 14:40:11 UTC  CROP  P10 P10_c01.jpg scan_box=367,988,664,1074 size=700x203
2026-12-03 14:40:11 UTC  CROP  P11 P11_c01.jpg scan_box=1293,1167,1369,1242 size=700x691
2026-12-03 14:40:11 UTC  CROP  P12 P12_c01.jpg scan_box=1353,1173,1509,1240 size=700x301
2026-12-03 14:40:12 UTC  CROP  P13 P13_c01.jpg scan_box=826,1476,984,1531 size=700x244
2026-12-03 14:40:12 UTC  CROP  P14 P14_c01.jpg scan_box=392,1554,552,1612 size=700x254
2026-12-03 14:40:12 UTC  CROP  P15 P15_c01.jpg scan_box=414,1622,785,1729 size=700x202
2026-12-03 14:40:12 UTC  CROP  P15 P15_c02.jpg scan_box=784,1613,1244,1724 size=700x169
2026-12-03 14:40:12 UTC  CROP  P15 P15_c03.jpg scan_box=1248,1610,1594,1716 size=700x214
2026-12-03 14:40:12 UTC  CROP  P17 P17_c01.jpg scan_box=50,438,371,604 size=700x362 on=G03
2026-12-03 14:41:25 UTC  READINGS  places=13 letters=26 seen_sha256=02a00a4f07b20894b22ff65662fb7440d94d208ada945646694cc4054fc256c2
2026-12-03 14:43:40 UTC  APPLY  places=13 changed=2 page_sha256=b236aef1cf9b7c95496de19cf5fcf2e749aa68e460948fc573c7bf50e1f0520b answers_sha256=2ecf7890e8f948d5f3be77a709a1c6eef0a163ade39492c6d07d1e9534d2d476 unknown_commands=0
2026-12-03 14:43:41 UTC  DONE  all conditions hold
2026-12-03 14:44:27 UTC  DONE  all conditions hold
```
