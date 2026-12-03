# How the run worked: Q57_17_57_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_17_57_219

Page: cote 57, scan 219. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:48 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=8
2026-12-03 15:17:39 UTC  CROP  P02 P02_c01.jpg scan_box=877,211,1014,267 size=700x286
2026-12-03 15:17:39 UTC  CROP  P03 P03_c01.jpg scan_box=409,290,778,421 size=700x249
2026-12-03 15:17:39 UTC  CROP  P04 P04_c01.jpg scan_box=415,446,814,622 size=700x309
2026-12-03 15:17:39 UTC  CROP  P04 P04_c02.jpg scan_box=1361,445,1621,586 size=700x380
2026-12-03 15:17:40 UTC  CROP  P06 P06_c01.jpg scan_box=313,932,460,1037 size=700x500
2026-12-03 15:17:40 UTC  CROP  P07 P07_c01.jpg scan_box=1314,918,1485,1047 size=700x528
2026-12-03 15:17:40 UTC  CROP  P08 P08_c01.jpg scan_box=1213,1063,1505,1193 size=700x312
2026-12-03 15:18:01 UTC  CROP  X01 X01_c01.jpg scan_box=1026,107,1391,203 size=700x184 on=G01
2026-12-03 15:18:01 UTC  CROP  P05 P05_c01.jpg scan_box=568,660,998,766 size=700x173
2026-12-03 15:19:00 UTC  READINGS  places=6 letters=10 seen_sha256=e5c9984ba30d2b9599b197198071c04198bd24dcd448eca323479049d6dad748
2026-12-03 15:22:01 UTC  APPLY  places=6 changed=4 page_sha256=db610be909ee7a3aaf94e359742ee5100a02a09cffc74fc68dcf583531bbadc2 answers_sha256=198ee3ea2ddf60b29346dd6c701bc177e1665ba3773f0685a0235c168c986824 unknown_commands=0
2026-12-03 15:22:02 UTC  DONE  all conditions hold
2026-12-03 15:22:28 UTC  DONE  all conditions hold
```
