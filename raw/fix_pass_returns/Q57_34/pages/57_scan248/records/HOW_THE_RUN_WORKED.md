# How the run worked: Q57_34_57_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_34_57_248

Page: cote 57, scan 248. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:50 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-03 15:25:30 UTC  CROP  P01 P01_c01.jpg scan_box=1074,554,1558,653 size=700x143
2026-12-03 15:25:31 UTC  CROP  P02 P02_c01.jpg scan_box=692,871,811,941 size=700x412
2026-12-03 15:25:31 UTC  CROP  P04 P04_c01.jpg scan_box=1263,1109,1522,1188 size=700x214
2026-12-03 15:25:31 UTC  CROP  P05 P05_c01.jpg scan_box=1210,1205,1337,1285 size=700x441
2026-12-03 15:25:31 UTC  CROP  P06 P06_c01.jpg scan_box=559,1381,751,1498 size=700x427
2026-12-03 15:25:32 UTC  CROP  P07 P07_c01.jpg scan_box=300,1500,469,1558 size=700x240
2026-12-03 15:25:32 UTC  CROP  P08 P08_c01.jpg scan_box=724,1486,1102,1574 size=700x163
2026-12-03 15:25:32 UTC  CROP  P09 P09_c01.jpg scan_box=802,1570,968,1653 size=700x350
2026-12-03 15:25:33 UTC  CROP  P10 P10_c01.jpg scan_box=477,1670,572,1733 size=700x464
2026-12-03 15:25:33 UTC  CROP  P11 P11_c01.jpg scan_box=706,1801,990,1917 size=700x286
2026-12-03 15:25:33 UTC  CROP  P11 P11_c02.jpg scan_box=1083,1809,1267,1899 size=700x342
2026-12-03 15:25:33 UTC  CROP  P11 P11_c03.jpg scan_box=1276,1809,1450,1918 size=700x439
2026-12-03 15:26:46 UTC  READINGS  places=10 letters=20 seen_sha256=541199d7c5965fed639de9f0c4109c52aad6977457cd88bf95cc66dcd3f07144
2026-12-03 15:28:11 UTC  CROP  X01 X01_c01.jpg scan_box=1089,573,1194,636 size=700x420 on=G01
2026-12-03 15:29:10 UTC  APPLY  places=10 changed=3 page_sha256=79bbdca82fb138ae2fdecd09fd7720aa430e0fad98e1f5e8ed4de0a31b21c6b1 answers_sha256=12237554db30392e7b3481379591a4d272ca1c30d5f008ef57de7c4812bd8339 unknown_commands=0
2026-12-03 15:29:10 UTC  DONE  all conditions hold
```
