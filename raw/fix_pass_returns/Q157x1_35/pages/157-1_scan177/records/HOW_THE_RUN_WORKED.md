# How the run worked: Q157x1_35_157-1_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_35_157-1_177

Page: cote 157-1, scan 177. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |

Changed without a close-up: P19 (none (G04 x0.61)).

## The log

```
2026-12-03 18:14:55 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=21
2026-12-03 18:15:37 UTC  CROP  P02 P02_c01.jpg scan_box=1397,5,1612,100 size=700x309
2026-12-03 18:15:37 UTC  CROP  P10 P10_c01.jpg scan_box=269,795,567,887 size=700x216
2026-12-03 18:15:37 UTC  CROP  P11 P11_c01.jpg scan_box=536,877,826,979 size=700x246
2026-12-03 18:15:38 UTC  CROP  P12 P12_c01.jpg scan_box=256,1108,482,1199 size=700x282
2026-12-03 18:15:38 UTC  CROP  P13 P13_c01.jpg scan_box=1235,1267,1337,1374 size=667x700
2026-12-03 18:16:32 UTC  READINGS  places=5 letters=5 seen_sha256=1afca8a51a4725090c7b592dcdf3812c19c75e1daa976508e4408a1c845eb1cf
2026-12-03 18:17:18 UTC  CROP  X01 X01_c01.jpg scan_box=1506,50,1590,98 size=700x400 on=G01
2026-12-03 18:17:18 UTC  CROP  X02 X02_c01.jpg scan_box=273,725,355,775 size=700x427 on=G02
2026-12-03 18:18:23 UTC  APPLY  places=5 changed=8 page_sha256=cc2e9a2934353e44a9fd74e0b89a5aa7a3b59e24d584a38f0d93352a85fd13b3 answers_sha256=ba540d33fc5a27529687bb42565851677c6190c2d042ae78add39c54f3414508 unknown_commands=0
2026-12-03 18:18:23 UTC  DONE  all conditions hold
```
