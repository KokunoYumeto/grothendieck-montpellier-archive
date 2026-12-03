# How the run worked: Q157x1_36_157-1_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_36_157-1_183

Page: cote 157-1, scan 183. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=39
2026-12-03 15:29:22 UTC  CROP  P02 P02_c01.jpg scan_box=1168,104,1464,206 size=700x241 on=G01
2026-12-03 15:29:22 UTC  CROP  P04 P04_c01.jpg scan_box=965,236,1034,312 size=636x700 on=G01
2026-12-03 15:29:22 UTC  CROP  P05 P05_c01.jpg scan_box=1024,235,1318,315 size=700x190 on=G01
2026-12-03 15:29:22 UTC  CROP  P12 P12_c01.jpg scan_box=741,450,1401,555 size=700x111 on=G01
2026-12-03 15:29:23 UTC  CROP  P17 P17_c01.jpg scan_box=599,703,1159,795 size=700x115 on=G02
2026-12-03 15:29:23 UTC  CROP  P17 P17_c02.jpg scan_box=1119,674,1672,771 size=700x123 on=G02
2026-12-03 15:29:23 UTC  CROP  P18 P18_c01.jpg scan_box=382,752,927,872 size=700x154 on=G02
2026-12-03 15:29:23 UTC  CROP  P21 P21_c01.jpg scan_box=980,867,1244,952 size=700x225 on=G02
2026-12-03 15:29:24 UTC  CROP  P23 P23_c01.jpg scan_box=776,1044,1308,1162 size=700x155 on=G02
2026-12-03 15:29:24 UTC  CROP  P25 P25_c01.jpg scan_box=688,1185,946,1289 size=700x282 on=G02
2026-12-03 15:29:24 UTC  CROP  P29 P29_c01.jpg scan_box=263,1904,349,1961 size=700x464 on=M01
2026-12-03 15:29:24 UTC  CROP  P32 P32_c01.jpg scan_box=649,1937,809,2012 size=700x328 on=G03
2026-12-03 15:29:25 UTC  CROP  P34 P34_c01.jpg scan_box=256,2073,341,2135 size=700x511 on=G04
2026-12-03 15:29:25 UTC  CROP  P36 P36_c01.jpg scan_box=708,1992,1014,2094 size=700x233 on=G04
2026-12-03 15:29:25 UTC  CROP  P38 P38_c01.jpg scan_box=608,2178,906,2295 size=700x275 on=G04
2026-12-03 15:29:25 UTC  CROP  P39 P39_c01.jpg scan_box=1235,2205,1416,2271 size=700x255 on=G04
2026-12-03 15:29:26 UTC  CROP  P41 P41_c01.jpg scan_box=12,431,363,636 size=700x409 on=G01
2026-12-03 15:29:26 UTC  CROP  P42 P42_c01.jpg scan_box=14,640,350,768 size=700x267 on=G01
2026-12-03 15:29:26 UTC  CROP  P43 P43_c01.jpg scan_box=244,818,789,928 size=700x141 on=G02
2026-12-03 15:29:27 UTC  CROP  P43 P43_c02.jpg scan_box=15,912,437,1157 size=700x406 on=G02
2026-12-03 15:29:27 UTC  CROP  P44 P44_c01.jpg scan_box=17,1811,556,2258 size=700x581 on=M01
2026-12-03 15:32:39 UTC  READINGS  places=19 letters=19 seen_sha256=598c662eaec4424f708678628fb889d1c2f745692dbf5b3fbc68534d54032dc3
2026-12-03 15:36:40 UTC  CROP  P20 P20_c01.jpg scan_box=838,840,1162,922 size=700x177 on=G02
2026-12-03 15:38:05 UTC  APPLY  places=19 changed=11 page_sha256=29e6d1db988e90f654ba48f373b13301d387f07d6320ab5015c29653c45a3729 answers_sha256=bd571c673eef459786585f81f36f3f3134cf3c197f7ff1e467e819a8d6ce1b2c unknown_commands=0
2026-12-03 15:38:05 UTC  DONE  all conditions hold
2026-12-03 15:59:54 UTC  DONE  all conditions hold
```
