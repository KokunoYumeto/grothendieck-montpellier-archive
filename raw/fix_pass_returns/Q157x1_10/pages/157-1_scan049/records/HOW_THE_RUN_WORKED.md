# How the run worked: Q157x1_10_157-1_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_10_157-1_049

Page: cote 157-1, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:13 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=23
2026-12-03 16:09:35 UTC  CROP  P05 P05_c01.jpg scan_box=1095,665,1168,739 size=691x700
2026-12-03 16:09:35 UTC  CROP  P08 P08_c01.jpg scan_box=1012,886,1193,971 size=700x329
2026-12-03 16:09:35 UTC  CROP  P10 P10_c01.jpg scan_box=445,1270,572,1335 size=700x358
2026-12-03 16:09:35 UTC  CROP  P11 P11_c01.jpg scan_box=176,1329,801,1476 size=700x165
2026-12-03 16:09:36 UTC  CROP  P12 P12_c01.jpg scan_box=811,1430,961,1514 size=700x392 on=G04
2026-12-03 16:09:36 UTC  CROP  P13 P13_c01.jpg scan_box=214,1613,368,1733 size=700x545 on=G04
2026-12-03 16:09:36 UTC  CROP  P17 P17_c01.jpg scan_box=543,1748,727,1809 size=700x232
2026-12-03 16:09:36 UTC  CROP  P18 P18_c01.jpg scan_box=777,1717,1045,1792 size=700x196
2026-12-03 16:09:36 UTC  CROP  P22 P22_c01.jpg scan_box=636,2038,990,2172 size=700x265
2026-12-03 16:09:37 UTC  CROP  P24 P24_c01.jpg scan_box=15,2110,255,2347 size=700x691 on=G05
2026-12-03 16:09:37 UTC  CROP  X01 X01_c01.jpg scan_box=1088,1958,1522,2056 size=700x158 on=G05
2026-12-03 16:12:32 UTC  READINGS  places=10 letters=10 seen_sha256=764f1418b3c54a2ec6d5aff770fd4c7c330bfd94555afb7141473d45c32fd5fc
2026-12-03 16:14:37 UTC  CROP  X02 X02_c01.jpg scan_box=392,1747,548,1836 size=700x399 on=G05
2026-12-03 16:16:24 UTC  APPLY  places=10 changed=11 page_sha256=b56f26210e917bb9dd9ffc18ae2879ced7b8c5ad834df2cb727504341104c574 answers_sha256=b97420ef4fa28dc9e531c53c5b6c534f539f23e6555bfa7ed4ebcd398b718746 unknown_commands=0
2026-12-03 16:16:24 UTC  DONE  all conditions hold
2026-12-03 16:31:33 UTC  DONE  all conditions hold
```
