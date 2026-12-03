# How the run worked: Q157x5_85_157-5_427

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_85_157-5_427

Page: cote 157-5, scan 427. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:13 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 15:52:33 UTC  CROP  P02 P02_c01.jpg scan_box=346,130,683,215 size=700x177
2026-12-03 15:52:33 UTC  CROP  P04 P04_c01.jpg scan_box=901,94,1421,210 size=700x156
2026-12-03 15:52:33 UTC  CROP  P14 P14_c01.jpg scan_box=587,737,968,856 size=700x219
2026-12-03 15:52:33 UTC  CROP  P15 P15_c01.jpg scan_box=330,836,829,988 size=700x213
2026-12-03 15:52:34 UTC  CROP  P15 P15_c02.jpg scan_box=992,804,1256,908 size=700x276
2026-12-03 15:52:34 UTC  CROP  P17 P17_c01.jpg scan_box=251,1037,605,1122 size=700x168 on=M01
2026-12-03 15:52:34 UTC  CROP  P19 P19_c01.jpg scan_box=249,2139,491,2245 size=700x307
2026-12-03 15:52:34 UTC  CROP  P20 P20_c01.jpg scan_box=1113,2039,1259,2124 size=700x408
2026-12-03 15:52:35 UTC  CROP  P22 P22_c01.jpg scan_box=11,969,200,1114 size=700x537 on=page.jpg
2026-12-03 15:52:35 UTC  CROP  P23 P23_c01.jpg scan_box=816,891,1271,1156 size=700x408 on=G02
2026-12-03 15:52:35 UTC  CROP  P23 P23_c02.jpg scan_box=1222,888,1662,1133 size=700x390 on=G02
2026-12-03 15:54:02 UTC  CROP  P15 P15_c03.jpg scan_box=1008,751,1230,824 size=700x230
2026-12-03 15:54:34 UTC  READINGS  places=9 letters=9 seen_sha256=9cfe3a463667b85775bbb226d4983cc09aa9438698e6bcbce4963581bf0a560a
2026-12-03 15:56:57 UTC  CROP  X01 X01_c01.jpg scan_box=249,1310,339,1365 size=700x428 on=M01
2026-12-03 15:58:02 UTC  APPLY  places=9 changed=10 page_sha256=e1c7a1b38ef8634a22b93d18e1f8919123f6a10715aa5c848c49f9660c265b5b answers_sha256=ce3c34051395a99b6236beaa1843a831a5aeddc0b11ac867a1e02f19f2cd541c unknown_commands=0
2026-12-03 15:58:02 UTC  DONE  all conditions hold
```
