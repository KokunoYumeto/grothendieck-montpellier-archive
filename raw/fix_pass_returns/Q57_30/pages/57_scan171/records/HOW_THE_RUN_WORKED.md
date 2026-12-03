# How the run worked: Q57_30_57_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_30_57_171

Page: cote 57, scan 171. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:15 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=12
2026-12-03 14:58:03 UTC  CROP  P01 P01_c01.jpg scan_box=605,56,1074,131 size=700x112
2026-12-03 14:58:03 UTC  CROP  P04 P04_c01.jpg scan_box=289,186,362,262 size=672x700
2026-12-03 14:58:03 UTC  CROP  P05 P05_c01.jpg scan_box=561,185,733,244 size=700x240
2026-12-03 14:58:03 UTC  CROP  P06 P06_c01.jpg scan_box=1272,190,1358,249 size=700x480
2026-12-03 14:58:04 UTC  CROP  P10 P10_c01.jpg scan_box=1189,330,1300,396 size=700x416
2026-12-03 14:58:04 UTC  CROP  P11 P11_c01.jpg scan_box=689,405,947,473 size=700x184
2026-12-03 14:58:04 UTC  CROP  X01 X01_c01.jpg scan_box=1436,14,1622,76 size=700x233 on=G01
2026-12-03 14:58:41 UTC  READINGS  places=8 letters=16 seen_sha256=23b832aa42a06ec1c2e3dfe6b9f8926d9db608e333eea59edd27cd005bab4949
2026-12-03 14:59:15 UTC  CROP  X02 X02_c01.jpg scan_box=880,126,1097,186 size=700x194 on=G01
2026-12-03 14:59:16 UTC  CROP  X03 X03_c01.jpg scan_box=1004,181,1170,255 size=700x312 on=G01
2026-12-03 15:00:09 UTC  APPLY  places=8 changed=4 page_sha256=8e8079354e31878a1013cf7a098e0b4406d9d2124c8ea762f49a2982004b07e3 answers_sha256=8eb71962328aad12ba07de739c2a0ab7ce704835c3e28bb9fe3048e8c78d110d unknown_commands=0
2026-12-03 15:00:09 UTC  DONE  all conditions hold
```
