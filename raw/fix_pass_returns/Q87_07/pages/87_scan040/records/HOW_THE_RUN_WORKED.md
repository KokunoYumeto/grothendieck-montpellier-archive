# How the run worked: Q87_07_87_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_07_87_040

Page: cote 87, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:49 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=45
2026-12-02 13:05:10 UTC  CROP  P02 P02_c01.jpg scan_box=1047,16,1230,133 size=700x448
2026-12-02 13:05:11 UTC  CROP  P07 P07_c01.jpg scan_box=733,310,1261,409 size=700x131
2026-12-02 13:05:11 UTC  CROP  P10 P10_c01.jpg scan_box=94,642,363,813 size=700x445
2026-12-02 13:05:11 UTC  CROP  P23 P23_c01.jpg scan_box=90,895,458,1114 size=700x417
2026-12-02 13:05:12 UTC  CROP  P24 P24_c01.jpg scan_box=645,1098,807,1207 size=700x471
2026-12-02 13:05:12 UTC  CROP  P26 P26_c01.jpg scan_box=1045,1250,1118,1312 size=700x595
2026-12-02 13:05:12 UTC  CROP  P27 P27_c01.jpg scan_box=1121,1242,1199,1312 size=700x628
2026-12-02 13:05:13 UTC  CROP  P31 P31_c01.jpg scan_box=428,1483,697,1540 size=700x148
2026-12-02 13:05:13 UTC  CROP  P32 P32_c01.jpg scan_box=365,1601,782,1712 size=700x186
2026-12-02 13:05:14 UTC  CROP  P33 P33_c01.jpg scan_box=668,1723,1123,1817 size=700x145
2026-12-02 13:05:14 UTC  CROP  P34 P34_c01.jpg scan_box=275,1832,516,1935 size=700x299
2026-12-02 13:05:15 UTC  CROP  P38 P38_c01.jpg scan_box=1034,1888,1193,1969 size=700x357
2026-12-02 13:05:15 UTC  CROP  P45 P45_c01.jpg scan_box=401,2258,689,2325 size=700x163
2026-12-02 13:05:16 UTC  CROP  P48 P48_c01.jpg scan_box=7,1499,219,1886 size=383x700 on=page.jpg
2026-12-02 13:05:16 UTC  CROP  P48 P48_c02.jpg scan_box=7,1200,219,1543 size=433x700 on=page.jpg
2026-12-02 13:06:34 UTC  CROP  P11 P11_c01.jpg scan_box=209,638,310,722 size=700x582
2026-12-02 13:06:34 UTC  CROP  P12 P12_c01.jpg scan_box=256,682,345,772 size=692x700
2026-12-02 13:06:34 UTC  CROP  P13 P13_c01.jpg scan_box=96,706,260,787 size=700x346
2026-12-02 13:06:35 UTC  CROP  P14 P14_c01.jpg scan_box=252,724,364,808 size=700x525
2026-12-02 13:06:35 UTC  CROP  X01 X01_c01.jpg scan_box=447,534,542,626 size=700x678 on=G02
2026-12-02 13:09:05 UTC  CROP  P48 P48_c03.jpg scan_box=15,1619,196,1926 size=413x700 on=page.jpg
2026-12-02 13:09:59 UTC  READINGS  places=21 letters=42 seen_sha256=0c601e34550d93ecb3cf8179784a5069ef2e78f23fd49f25eddfba47c98f7254
2026-12-02 13:14:03 UTC  CROP  X02 X02_c01.jpg scan_box=96,640,353,803 size=700x444 on=G02
2026-12-02 13:14:03 UTC  CROP  P48 P48_c04.jpg scan_box=123,1543,184,1663 size=356x700 on=page.jpg
2026-12-02 13:15:49 UTC  APPLY  places=21 changed=7 page_sha256=f559d93acb1ead3475919c8955ccf8830e8cce0cecec8accaf9930effa4348e0 answers_sha256=3d2257e6b4b206cb97514789f770a1a7a9f6c47611422db981a52af71ce53fbf unknown_commands=0
2026-12-02 13:15:49 UTC  DONE  all conditions hold
2026-12-02 13:30:08 UTC  DONE  all conditions hold
```
