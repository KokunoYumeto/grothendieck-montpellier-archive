# How the run worked: N34_15_34_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_167

Page: cote 34, scan 167. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:45:49 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-01 17:46:32 UTC  CROP  P06 P06_c01.jpg scan_box=1497,317,1663,419 size=700x430
2026-12-01 17:46:33 UTC  CROP  P12 P12_c01.jpg scan_box=670,756,1112,836 size=700x127
2026-12-01 17:46:34 UTC  CROP  P15 P15_c01.jpg scan_box=546,1089,1107,1172 size=700x104
2026-12-01 17:46:35 UTC  CROP  P15 P15_c02.jpg scan_box=1098,1023,1666,1153 size=700x160
2026-12-01 17:46:36 UTC  CROP  P19 P19_c01.jpg scan_box=1359,1277,1618,1361 size=700x227
2026-12-01 17:46:37 UTC  CROP  P27 P27_c01.jpg scan_box=231,1997,618,2070 size=700x132
2026-12-01 17:46:38 UTC  CROP  P29 P29_c01.jpg scan_box=1062,2041,1250,2095 size=700x201
2026-12-01 17:46:39 UTC  CROP  P30 P30_c01.jpg scan_box=1200,2044,1380,2116 size=700x280
2026-12-01 17:47:05 UTC  READINGS  places=7 letters=14 seen_sha256=7a3cd701629eb7baf139c0c8f025dc0f9deae5f314bb13c28b9e8803850e765d
2026-12-01 17:47:37 UTC  CROP  P15 P15_c03.jpg scan_box=1249,1085,1463,1133 size=700x157
2026-12-01 17:47:37 UTC  CROP  P19 P19_c02.jpg scan_box=1518,1286,1614,1339 size=700x386
2026-12-01 17:48:18 UTC  APPLY  places=7 changed=1 page_sha256=815f672c14bb57a3498725a5f17b121b5fe9d8f6d7611fde73a73a941d47dba2 answers_sha256=fccb702678c73ca58948e83a71d9aeb46daf89cae20dfdbd163f542536fdb21d unknown_commands=0
2026-12-01 17:48:18 UTC  DONE  all conditions hold
2026-12-01 18:09:40 UTC  DONE  all conditions hold
```
