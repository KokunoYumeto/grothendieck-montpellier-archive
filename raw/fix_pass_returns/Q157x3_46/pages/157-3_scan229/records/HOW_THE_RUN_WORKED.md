# How the run worked: Q157x3_46_157-3_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_46_157-3_229

Page: cote 157-3, scan 229. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:44 UTC.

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
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:53:06 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=20
2026-12-03 18:54:08 UTC  CROP  P01 P01_c01.jpg scan_box=242,52,405,134 size=700x352
2026-12-03 18:54:08 UTC  CROP  P05 P05_c01.jpg scan_box=516,149,810,256 size=700x255
2026-12-03 18:54:08 UTC  CROP  P06 P06_c01.jpg scan_box=1245,162,1636,274 size=700x201
2026-12-03 18:54:08 UTC  CROP  P07 P07_c01.jpg scan_box=890,256,991,343 size=700x603
2026-12-03 18:54:08 UTC  CROP  P08 P08_c01.jpg scan_box=273,368,737,475 size=700x161
2026-12-03 18:54:08 UTC  CROP  P11 P11_c01.jpg scan_box=731,915,1305,1058 size=700x174
2026-12-03 18:54:09 UTC  CROP  P11 P11_c02.jpg scan_box=870,807,1275,944 size=700x237
2026-12-03 18:54:09 UTC  CROP  P11 P11_c03.jpg scan_box=1254,772,1636,918 size=700x268
2026-12-03 18:54:09 UTC  CROP  P16 P16_c01.jpg scan_box=291,1663,722,1806 size=700x232
2026-12-03 18:55:26 UTC  READINGS  places=7 letters=7 seen_sha256=0d2ca1a9250100aad99462436e9acea45cbf4ca166a022e78831ce168bd42e28
2026-12-03 18:58:23 UTC  CROP  X01 X01_c01.jpg scan_box=934,544,1054,636 size=700x537 on=G02
2026-12-03 18:59:20 UTC  APPLY  places=7 changed=7 page_sha256=5b01e539e12ce90902429519bc3ebe634930ebf406fdad5f191b5cb452487423 answers_sha256=2027d475f671d124ef68671df86847d65059363a311d109f9be650f935354fce unknown_commands=0
2026-12-03 18:59:20 UTC  DONE  all conditions hold
2026-12-03 19:11:44 UTC  DONE  all conditions hold
```
