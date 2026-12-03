# How the run worked: Q157x5_43_157-5_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_43_157-5_219

Page: cote 157-5, scan 219. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:00 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 15:51:47 UTC  CROP  P01 P01_c01.jpg scan_box=387,517,691,619 size=700x235
2026-12-03 15:51:47 UTC  CROP  P02 P02_c01.jpg scan_box=1190,547,1268,650 size=530x700
2026-12-03 15:51:47 UTC  CROP  P03 P03_c01.jpg scan_box=235,818,436,907 size=700x310
2026-12-03 15:51:48 UTC  CROP  P06 P06_c01.jpg scan_box=609,978,945,1101 size=700x256
2026-12-03 15:51:48 UTC  CROP  P07 P07_c01.jpg scan_box=1072,1067,1228,1160 size=700x417
2026-12-03 15:51:48 UTC  CROP  P08 P08_c01.jpg scan_box=1272,1133,1381,1210 size=700x494
2026-12-03 15:51:48 UTC  CROP  P11 P11_c01.jpg scan_box=1422,1309,1659,1405 size=700x284
2026-12-03 15:51:49 UTC  CROP  P12 P12_c01.jpg scan_box=415,1497,725,1583 size=700x194
2026-12-03 15:51:49 UTC  CROP  P17 P17_c01.jpg scan_box=397,1862,608,1971 size=700x362
2026-12-03 15:51:49 UTC  CROP  P18 P18_c01.jpg scan_box=826,2126,991,2214 size=700x373
2026-12-03 15:51:49 UTC  CROP  P19 P19_c01.jpg scan_box=35,1109,452,1405 size=700x497
2026-12-03 15:53:20 UTC  CROP  P19 P19_c02.jpg scan_box=15,930,607,1549 size=669x700 on=page.jpg
2026-12-03 15:54:01 UTC  READINGS  places=11 letters=11 seen_sha256=2dbdf89822879a9c4aa7da21ff766680188fcc1142c5ae87fc7ec00e4eb10de2
2026-12-03 15:57:11 UTC  CROP  X01 X01_c01.jpg scan_box=1020,1485,1355,1584 size=700x207 on=G02
2026-12-03 15:58:26 UTC  CROP  X02 X02_c01.jpg scan_box=510,91,882,208 size=700x220 on=page.jpg
2026-12-03 16:01:05 UTC  APPLY  places=11 changed=10 page_sha256=44cb7cd335105c0dc3008410b2bf1fbbf19c37a37fbfa97d937cbe3e6b6c6f6a answers_sha256=d5ef14759dbf8789a1c2f39ef15c4685ca93d686633f4e99f7ba38e353adbfb7 unknown_commands=0
2026-12-03 16:01:05 UTC  DONE  all conditions hold
2026-12-03 16:06:34 UTC  DONE  all conditions hold
```
