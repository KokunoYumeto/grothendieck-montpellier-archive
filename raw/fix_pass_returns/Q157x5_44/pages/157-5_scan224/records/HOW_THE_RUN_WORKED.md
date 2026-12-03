# How the run worked: Q157x5_44_157-5_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_44_157-5_224

Page: cote 157-5, scan 224. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:51 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=21
2026-12-03 15:43:24 UTC  CROP  P02 P02_c01.jpg scan_box=957,90,1050,182 size=700x692
2026-12-03 15:43:24 UTC  CROP  P03 P03_c01.jpg scan_box=1520,75,1673,194 size=700x544
2026-12-03 15:43:24 UTC  CROP  P08 P08_c01.jpg scan_box=411,780,525,917 size=582x700
2026-12-03 15:43:25 UTC  CROP  P11 P11_c01.jpg scan_box=1126,807,1573,934 size=700x199
2026-12-03 15:43:25 UTC  CROP  P13 P13_c01.jpg scan_box=1158,946,1344,1053 size=700x403
2026-12-03 15:43:25 UTC  CROP  P15 P15_c01.jpg scan_box=305,1431,638,1554 size=700x259 on=G04
2026-12-03 15:43:25 UTC  CROP  P16 P16_c01.jpg scan_box=313,1570,531,1658 size=700x283
2026-12-03 15:43:25 UTC  CROP  P16 P16_c02.jpg scan_box=1388,1435,1665,1534 size=700x250
2026-12-03 15:43:26 UTC  CROP  P18 P18_c01.jpg scan_box=669,1958,1149,2086 size=700x187
2026-12-03 15:43:26 UTC  CROP  P22 P22_c01.jpg scan_box=19,355,380,911 size=454x700 on=page.jpg
2026-12-03 15:44:47 UTC  CROP  P16 P16_c03.jpg scan_box=844,1581,1001,1698 size=700x522
2026-12-03 15:44:48 UTC  CROP  P22 P22_c02.jpg scan_box=55,471,196,659 size=525x700 on=page.jpg
2026-12-03 15:45:49 UTC  READINGS  places=9 letters=9 seen_sha256=28d9f5991f659d9516daf4ce33abe614954ee6631ce3566282d06c1a6c85d859
2026-12-03 15:46:19 UTC  CROP  X01 X01_c01.jpg scan_box=1156,661,1424,773 size=700x293 on=G02
2026-12-03 15:46:20 UTC  CROP  X02 X02_c01.jpg scan_box=616,864,782,974 size=700x464 on=G02
2026-12-03 15:46:20 UTC  CROP  X03 X03_c01.jpg scan_box=486,1857,726,1993 size=700x397 on=G05
2026-12-03 15:49:29 UTC  APPLY  places=9 changed=10 page_sha256=775e0c5fdf7f40c843c862c8f65ea73d35a44b9162a8ad11dbaf956bdf65b1df answers_sha256=f91b8b89d2d9d7a3a02c19d80b84e0b97bf87044d258e58e9061160ff6d4f775 unknown_commands=0
2026-12-03 15:49:30 UTC  DONE  all conditions hold
2026-12-03 15:54:53 UTC  APPLY  places=9 changed=10 page_sha256=775e0c5fdf7f40c843c862c8f65ea73d35a44b9162a8ad11dbaf956bdf65b1df answers_sha256=f91b8b89d2d9d7a3a02c19d80b84e0b97bf87044d258e58e9061160ff6d4f775 unknown_commands=0
2026-12-03 15:54:53 UTC  DONE  all conditions hold
2026-12-03 15:59:33 UTC  DONE  all conditions hold
```
