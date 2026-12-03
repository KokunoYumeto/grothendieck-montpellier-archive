# How the run worked: Q157x2_47_157-2_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_47_157-2_235

Page: cote 157-2, scan 235. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |

Changed without a close-up: P04 (none (G01 x1.00)).

## The log

```
2026-12-03 15:57:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=18
2026-12-03 15:58:38 UTC  CROP  P01 P01_c01.jpg scan_box=973,74,1183,144 size=700x233
2026-12-03 15:58:39 UTC  CROP  P08 P08_c01.jpg scan_box=824,953,1013,1150 size=672x700
2026-12-03 15:58:39 UTC  CROP  P08 P08_c02.jpg scan_box=1243,1014,1404,1125 size=700x483
2026-12-03 15:58:40 UTC  CROP  P14 P14_c01.jpg scan_box=560,1701,871,1790 size=700x200
2026-12-03 15:58:41 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1668,1310,1763 size=700x221
2026-12-03 15:58:41 UTC  CROP  P18 P18_c01.jpg scan_box=281,2160,373,2228 size=700x517
2026-12-03 15:58:42 UTC  CROP  P18 P18_c02.jpg scan_box=529,2064,705,2213 size=700x593
2026-12-03 15:58:42 UTC  CROP  P18 P18_c03.jpg scan_box=973,2055,1265,2256 size=700x482
2026-12-03 15:59:55 UTC  READINGS  places=6 letters=6 seen_sha256=83299eaf67668eb5596620d833b2bce3e6a061c2fbb05ef873c996e4bc07d9e4
2026-12-03 16:01:23 UTC  CROP  X01 X01_c01.jpg scan_box=962,1240,1045,1291 size=700x430 on=G04
2026-12-03 16:01:54 UTC  APPLY  places=6 changed=7 page_sha256=5093533007ff1dbf2884bb5ec2cf3974090cd9802b133bd1dbb03c178205e23e answers_sha256=0ac83cace1761bbe1ec3724e8db41356bfbee5530af7e2c6c00ca23ef1647c19 unknown_commands=0
2026-12-03 16:01:54 UTC  DONE  all conditions hold
```
