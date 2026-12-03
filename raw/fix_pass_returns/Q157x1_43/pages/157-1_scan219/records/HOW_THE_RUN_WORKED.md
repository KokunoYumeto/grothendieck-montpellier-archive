# How the run worked: Q157x1_43_157-1_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_43_157-1_219

Page: cote 157-1, scan 219. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:39 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-03 16:02:32 UTC  CROP  P02 P02_c01.jpg scan_box=961,174,1051,250 size=700x591
2026-12-03 16:02:33 UTC  CROP  P03 P03_c01.jpg scan_box=205,299,396,391 size=700x337
2026-12-03 16:02:33 UTC  CROP  P05 P05_c01.jpg scan_box=214,410,431,490 size=700x258
2026-12-03 16:02:33 UTC  CROP  P06 P06_c01.jpg scan_box=861,360,1028,462 size=700x428
2026-12-03 16:02:33 UTC  CROP  P08 P08_c01.jpg scan_box=1043,564,1184,627 size=700x313
2026-12-03 16:02:34 UTC  CROP  P11 P11_c01.jpg scan_box=965,794,1177,901 size=700x353
2026-12-03 16:02:34 UTC  CROP  P11 P11_c02.jpg scan_box=1223,787,1438,888 size=700x329
2026-12-03 16:02:34 UTC  CROP  P12 P12_c01.jpg scan_box=383,976,597,1040 size=700x209
2026-12-03 16:02:34 UTC  CROP  P13 P13_c01.jpg scan_box=236,1062,315,1151 size=621x700
2026-12-03 16:02:34 UTC  CROP  P16 P16_c01.jpg scan_box=696,1256,806,1304 size=700x305
2026-12-03 16:02:34 UTC  CROP  P18 P18_c01.jpg scan_box=726,1851,981,1954 size=700x283
2026-12-03 16:02:35 UTC  CROP  P18 P18_c02.jpg scan_box=1131,1830,1393,1933 size=700x275
2026-12-03 16:02:35 UTC  CROP  X01 X01_c01.jpg scan_box=976,1952,1058,2006 size=700x461 on=G04
2026-12-03 16:02:35 UTC  CROP  X02 X02_c01.jpg scan_box=542,2292,619,2337 size=700x409 on=G06
2026-12-03 16:02:35 UTC  CROP  X03 X03_c01.jpg scan_box=998,2254,1259,2326 size=700x193 on=G06
2026-12-03 16:03:36 UTC  READINGS  places=10 letters=10 seen_sha256=05846d9cf8f220b2d6cc0051eeb522e42d896173d2e897bf590954ac3edc870f
2026-12-03 16:06:06 UTC  APPLY  places=10 changed=13 page_sha256=b7d60270f6bcbd629145fdad06dd5e4befc0883cd16c22f19daa71496250b937 answers_sha256=4daea3d4002c45610a671901f469f33d54fcd36ab84bc39e9fab93c4078110ff unknown_commands=0
2026-12-03 16:06:07 UTC  DONE  all conditions hold
2026-12-03 16:12:07 UTC  DONE  all conditions hold
```
