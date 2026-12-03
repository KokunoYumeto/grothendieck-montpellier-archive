# How the run worked: Q157x5_69_157-5_345

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_69_157-5_345

Page: cote 157-5, scan 345. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:56 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 15:36:49 UTC  CROP  P01 P01_c01.jpg scan_box=734,596,833,674 size=700x552
2026-12-03 15:36:50 UTC  CROP  P02 P02_c01.jpg scan_box=582,994,785,1092 size=700x338
2026-12-03 15:36:51 UTC  CROP  P02 P02_c02.jpg scan_box=828,1001,1045,1104 size=700x332
2026-12-03 15:36:51 UTC  CROP  P03 P03_c01.jpg scan_box=532,1145,757,1324 size=700x557
2026-12-03 15:36:52 UTC  CROP  P05 P05_c01.jpg scan_box=836,1264,1095,1370 size=700x286
2026-12-03 15:36:52 UTC  CROP  P07 P07_c01.jpg scan_box=261,1498,534,1592 size=700x241
2026-12-03 15:36:53 UTC  CROP  P09 P09_c01.jpg scan_box=265,1805,407,1927 size=700x601
2026-12-03 15:36:53 UTC  CROP  P10 P10_c01.jpg scan_box=471,1815,840,1932 size=700x222
2026-12-03 15:36:54 UTC  CROP  P11 P11_c01.jpg scan_box=587,1974,1041,2137 size=700x251
2026-12-03 15:36:54 UTC  CROP  P12 P12_c01.jpg scan_box=485,2124,975,2260 size=700x194
2026-12-03 15:36:55 UTC  CROP  P12 P12_c02.jpg scan_box=1186,2053,1670,2176 size=700x178
2026-12-03 15:38:32 UTC  READINGS  places=9 letters=9 seen_sha256=7c326ee636c61827a2949813b5ad5f7193406e2f6b4143e94b0c39a6c2167b78
2026-12-03 15:39:49 UTC  CROP  X01 X01_c01.jpg scan_box=1064,1854,1502,2001 size=700x235 on=G03
2026-12-03 15:41:06 UTC  APPLY  places=9 changed=7 page_sha256=c5d4ace7c3004b2e96810130daa6eebe678cf92dfef31fd4707003a39b4bf375 answers_sha256=2cfd3593fee3a5622007723e3ac8112f3eaa4f49c28c0bed5e2b30248897fb7b unknown_commands=0
2026-12-03 15:41:06 UTC  DONE  all conditions hold
2026-12-03 16:04:16 UTC  DONE  all conditions hold
```
