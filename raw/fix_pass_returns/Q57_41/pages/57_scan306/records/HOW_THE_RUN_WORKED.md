# How the run worked: Q57_41_57_306

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_41_57_306

Page: cote 57, scan 306. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:57 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=10
2026-12-03 11:57:14 UTC  CROP  P01 P01_c01.jpg scan_box=362,70,483,142 size=700x417
2026-12-03 11:57:14 UTC  CROP  P02 P02_c01.jpg scan_box=731,93,993,163 size=700x187
2026-12-03 11:57:14 UTC  CROP  P03 P03_c01.jpg scan_box=1129,51,1358,115 size=700x196
2026-12-03 11:57:14 UTC  CROP  P03 P03_c02.jpg scan_box=1442,53,1691,164 size=700x312
2026-12-03 11:57:14 UTC  CROP  P04 P04_c01.jpg scan_box=539,343,795,435 size=700x252
2026-12-03 11:57:14 UTC  CROP  P04 P04_c02.jpg scan_box=930,332,1344,425 size=700x157
2026-12-03 11:57:14 UTC  CROP  P05 P05_c01.jpg scan_box=141,444,290,532 size=700x413
2026-12-03 11:57:15 UTC  CROP  P06 P06_c01.jpg scan_box=621,400,791,500 size=700x412
2026-12-03 11:57:15 UTC  CROP  P07 P07_c01.jpg scan_box=1240,479,1652,545 size=700x112
2026-12-03 11:57:15 UTC  CROP  P08 P08_c01.jpg scan_box=350,661,885,749 size=700x115
2026-12-03 11:57:15 UTC  CROP  P09 P09_c01.jpg scan_box=470,718,1513,851 size=700x89
2026-12-03 11:57:15 UTC  CROP  P10 P10_c01.jpg scan_box=1395,1133,1643,1214 size=700x229
2026-12-03 11:57:15 UTC  CROP  P11 P11_c01.jpg scan_box=203,66,311,252 size=406x700 on=G01
2026-12-03 11:58:12 UTC  READINGS  places=11 letters=21 seen_sha256=50861378a9482454fed9f4f47d9711f2625e1b5c59a49ab2e5271035bcf450f0
2026-12-03 11:59:57 UTC  CROP  X01 X01_c01.jpg scan_box=1546,68,1687,167 size=700x491 on=G01
2026-12-03 11:59:57 UTC  CROP  X02 X02_c01.jpg scan_box=725,1148,1104,1234 size=700x159 on=G04
2026-12-03 12:02:25 UTC  APPLY  places=11 changed=12 page_sha256=596a183689ca76625a4c2f482ef9d6efa5c7158f0fc2373093cfd44f02439f58 answers_sha256=c2fa968b73fdce9e2a9aa064877729f554b343f71dbcdc4886bd2f00f2900f7c unknown_commands=0
2026-12-03 12:02:26 UTC  DONE  all conditions hold
```
