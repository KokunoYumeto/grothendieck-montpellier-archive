# How the run worked: WT34A_34_113

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_113

Page: cote 34, scan 113. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:11:43 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-01 14:11:59 UTC  CROP  P09 P09_c01.jpg scan_box=449,905,1140,1015 size=700x111
2026-12-01 14:11:59 UTC  CROP  P10 P10_c01.jpg scan_box=1223,918,1361,983 size=700x330
2026-12-01 14:11:59 UTC  CROP  P11 P11_c01.jpg scan_box=362,1063,732,1143 size=700x151
2026-12-01 14:11:59 UTC  CROP  P13 P13_c01.jpg scan_box=613,1239,756,1318 size=700x387
2026-12-01 14:11:59 UTC  CROP  P17 P17_c01.jpg scan_box=657,1491,958,1590 size=700x230
2026-12-01 14:12:00 UTC  CROP  P20 P20_c01.jpg scan_box=624,1761,770,1811 size=700x240
2026-12-01 14:12:15 UTC  CROP  P01 P01_c01.jpg scan_box=247,72,959,160 size=700x87 on=page.jpg
2026-12-01 14:12:15 UTC  CROP  P01 P01_c02.jpg scan_box=441,143,792,267 size=700x247 on=G01
2026-12-01 14:12:15 UTC  CROP  P03 P03_c01.jpg scan_box=1408,513,1674,669 size=700x411 on=page.jpg
2026-12-01 14:12:15 UTC  CROP  P03 P03_c02.jpg scan_box=842,412,1037,498 size=700x309 on=G01
2026-12-01 14:12:16 UTC  CROP  P11 P11_c02.jpg scan_box=360,1098,662,1176 size=700x181 on=G02
2026-12-01 14:12:16 UTC  CROP  P17 P17_c02.jpg scan_box=1090,1521,1325,1579 size=700x173 on=G03
2026-12-01 14:12:16 UTC  CROP  P10 P10_c02.jpg scan_box=1223,918,1420,993 size=700x266 on=G02
2026-12-01 14:12:32 UTC  CROP  P01 P01_c03.jpg scan_box=570,76,967,144 size=700x120 on=page.jpg
2026-12-01 14:12:33 UTC  CROP  P11 P11_c03.jpg scan_box=360,1101,673,1204 size=700x230 on=G02
2026-12-01 14:12:48 UTC  READINGS  places=8 letters=15 seen_sha256=d4604c98d1d7ff4dcc87d8e26987726b0cefbf354ba71b0c71a81268182efd2c
2026-12-01 14:13:08 UTC  CROP  P09 P09_c02.jpg scan_box=456,938,623,995 size=700x239 on=G02
2026-12-01 14:13:08 UTC  CROP  P09 P09_c03.jpg scan_box=667,925,810,980 size=700x269 on=G02
2026-12-01 14:13:08 UTC  CROP  P09 P09_c04.jpg scan_box=800,908,1140,962 size=700x111 on=G02
2026-12-01 14:13:08 UTC  CROP  P03 P03_c03.jpg scan_box=600,286,889,383 size=700x235 on=G01
2026-12-01 14:13:08 UTC  CROP  P03 P03_c04.jpg scan_box=999,273,1302,373 size=700x231 on=G01
2026-12-01 14:13:09 UTC  CROP  P03 P03_c05.jpg scan_box=1335,270,1590,348 size=700x214 on=G01
2026-12-01 14:13:25 UTC  CROP  P09 P09_c05.jpg scan_box=512,1181,691,1229 size=700x188 on=G02
2026-12-01 14:13:25 UTC  CROP  P03 P03_c06.jpg scan_box=602,423,770,496 size=700x304 on=G01
2026-12-01 14:13:57 UTC  APPLY-STOPPED  row P10: the braces of the reading '\deleted{\unsure{dans|tous}' do not balance; mend the reading.
2026-12-01 14:14:06 UTC  APPLY  places=8 changed=3 page_sha256=3f9120121a6de1c9c6e66a33e7dde8c07917065d5796aad98fab05935d313cf1 answers_sha256=2ab1c75136dc3d2371ba1f7e3d2dcacfcf05d5a242f938aa249df2fc6ae59397 unknown_commands=0
2026-12-01 14:14:06 UTC  DONE  all conditions hold
2026-12-01 14:36:27 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```
