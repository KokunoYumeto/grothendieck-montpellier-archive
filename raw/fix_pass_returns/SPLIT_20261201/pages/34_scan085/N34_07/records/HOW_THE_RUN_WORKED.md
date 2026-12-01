# How the run worked: N34_07_34_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_07_34_085

Page: cote 34, scan 85. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:48 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=10
2026-12-01 17:52:50 UTC  CROP  P05 P05_c01.jpg scan_box=627,229,811,297 size=700x259
2026-12-01 17:52:50 UTC  CROP  P07 P07_c01.jpg scan_box=684,313,940,395 size=700x224
2026-12-01 17:52:50 UTC  CROP  P09 P09_c01.jpg scan_box=18,326,279,524 size=700x531
2026-12-01 17:52:50 UTC  CROP  P11 P11_c01.jpg scan_box=552,627,727,863 size=519x700
2026-12-01 17:52:50 UTC  CROP  P11 P11_c02.jpg scan_box=930,627,1187,863 size=700x643
2026-12-01 17:52:51 UTC  CROP  P13 P13_c01.jpg scan_box=624,980,733,1050 size=700x450
2026-12-01 17:52:51 UTC  CROP  P15 P15_c01.jpg scan_box=1024,990,1193,1067 size=700x319
2026-12-01 17:52:51 UTC  CROP  P16 P16_c01.jpg scan_box=594,1090,730,1163 size=700x376
2026-12-01 17:52:51 UTC  CROP  P16 P16_c02.jpg scan_box=886,1088,1070,1162 size=700x282
2026-12-01 17:52:51 UTC  CROP  P21 P21_c01.jpg scan_box=539,1693,673,1771 size=700x407
2026-12-01 17:52:51 UTC  CROP  P21 P21_c02.jpg scan_box=685,1693,901,1768 size=700x243
2026-12-01 17:52:52 UTC  CROP  P21 P21_c03.jpg scan_box=969,1670,1159,1757 size=700x321
2026-12-01 17:52:52 UTC  CROP  P21 P21_c04.jpg scan_box=1246,1655,1460,1770 size=700x376 on=page.jpg
2026-12-01 17:52:52 UTC  CROP  P22 P22_c01.jpg scan_box=544,1893,808,1992 size=700x262
2026-12-01 17:52:52 UTC  CROP  P22 P22_c02.jpg scan_box=835,1867,1199,1979 size=700x215
2026-12-01 17:53:44 UTC  READINGS  places=9 letters=18 seen_sha256=188ea6c5fc8ccb949817c1e6ea3242f337fea779d7991a495e2507210c30f281
2026-12-01 17:55:28 UTC  APPLY  places=9 changed=4 page_sha256=0a333243f56c2193e4d7a8a556ca9ef17f9c70aa9713f896102fbb96310f4ea8 answers_sha256=5709ba05731c9737128ba4c6d2a068fb9a39eecbb9616dc5b6efddd109d9bf1f unknown_commands=0
2026-12-01 17:55:28 UTC  DONE  all conditions hold
2026-12-01 18:25:49 UTC  DONE  all conditions hold
```
