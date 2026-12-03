# How the run worked: Q157x2_37_157-2_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_37_157-2_186

Page: cote 157-2, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 19:06:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:52:28 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=18
2026-12-03 18:53:39 UTC  CROP  P04 P04_c01.jpg scan_box=1153,239,1276,331 size=700x524
2026-12-03 18:53:39 UTC  CROP  P05 P05_c01.jpg scan_box=1299,258,1505,330 size=700x245
2026-12-03 18:53:39 UTC  CROP  P07 P07_c01.jpg scan_box=525,448,854,558 size=700x234
2026-12-03 18:53:39 UTC  CROP  P07 P07_c02.jpg scan_box=1047,442,1288,532 size=700x261
2026-12-03 18:53:39 UTC  CROP  P08 P08_c01.jpg scan_box=658,649,870,749 size=700x330
2026-12-03 18:53:39 UTC  CROP  P08 P08_c02.jpg scan_box=888,639,1297,765 size=700x216
2026-12-03 18:53:39 UTC  CROP  P12 P12_c01.jpg scan_box=1418,1039,1631,1152 size=700x371
2026-12-03 18:53:40 UTC  CROP  P16 P16_c01.jpg scan_box=877,1763,1027,1870 size=700x499
2026-12-03 18:53:40 UTC  CROP  P18 P18_c01.jpg scan_box=780,1910,1046,1993 size=700x218
2026-12-03 18:55:20 UTC  READINGS  places=7 letters=7 seen_sha256=966b36b0df5616bea1cecab71bec3e757f4f30bdf80a4985bfee4e81ab2e27b3
2026-12-03 18:56:56 UTC  CROP  X01 X01_c01.jpg scan_box=1211,2165,1670,2321 size=700x238 on=page.jpg
2026-12-03 18:57:34 UTC  APPLY  places=7 changed=6 page_sha256=243ab9388db5e9884dd7c6ad40ddbdccfbfd4e138fff10962643a5eb544559f9 answers_sha256=f18a6d42fa956f846eb528995086331aa77dd2e813846f6970d4b93848931ba7 unknown_commands=0
2026-12-03 18:57:34 UTC  DONE  all conditions hold
2026-12-03 19:06:19 UTC  DONE  all conditions hold
```
