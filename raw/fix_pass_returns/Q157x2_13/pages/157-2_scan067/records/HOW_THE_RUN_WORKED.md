# How the run worked: Q157x2_13_157-2_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_13_157-2_067

Page: cote 157-2, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:33:49 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 18:35:15 UTC  CROP  P01 P01_c01.jpg scan_box=488,327,829,507 size=700x370
2026-12-03 18:35:15 UTC  CROP  P03 P03_c01.jpg scan_box=373,900,656,1014 size=700x282
2026-12-03 18:35:16 UTC  CROP  P04 P04_c01.jpg scan_box=1215,867,1426,940 size=700x242
2026-12-03 18:35:16 UTC  CROP  P06 P06_c01.jpg scan_box=775,1057,883,1152 size=700x616
2026-12-03 18:35:16 UTC  CROP  P08 P08_c01.jpg scan_box=1143,1294,1589,1413 size=700x187
2026-12-03 18:35:17 UTC  CROP  P10 P10_c01.jpg scan_box=1513,1398,1665,1497 size=700x456
2026-12-03 18:35:17 UTC  CROP  P11 P11_c01.jpg scan_box=496,1556,938,1657 size=700x160
2026-12-03 18:35:18 UTC  CROP  P12 P12_c01.jpg scan_box=1337,1702,1628,1827 size=700x301
2026-12-03 18:35:18 UTC  CROP  P13 P13_c01.jpg scan_box=1188,1797,1390,1889 size=700x319
2026-12-03 18:35:19 UTC  CROP  P16 P16_c01.jpg scan_box=1031,2094,1351,2190 size=700x210
2026-12-03 18:35:19 UTC  CROP  P17 P17_c01.jpg scan_box=232,2184,777,2344 size=700x206
2026-12-03 18:35:20 UTC  CROP  P17 P17_c02.jpg scan_box=763,2160,1557,2343 size=700x161
2026-12-03 18:35:20 UTC  CROP  X01 X01_c01.jpg scan_box=398,636,619,728 size=700x291 on=G01
2026-12-03 18:35:21 UTC  CROP  X02 X02_c01.jpg scan_box=870,917,1035,995 size=700x331 on=G02
2026-12-03 18:36:39 UTC  READINGS  places=11 letters=11 seen_sha256=88ceb762527e53caa7b25ae38142de545555e756fc407b6a77f6b4d963066882
2026-12-03 18:38:23 UTC  CROP  X03 X03_c01.jpg scan_box=402,1980,1091,2136 size=700x158 on=G04
2026-12-03 18:42:23 UTC  APPLY  places=11 changed=10 page_sha256=1218bce86121b64669d14c3ff75250ff18da0adaa7081e69771a05e7d7f18fc5 answers_sha256=874ca552a3ba9f7cc2e0ad283cd31547ae396b099c3f36ca4273fed01c3d2ee1 unknown_commands=0
2026-12-03 18:42:24 UTC  DONE  all conditions hold
2026-12-03 18:42:54 UTC  DONE  all conditions hold
```
