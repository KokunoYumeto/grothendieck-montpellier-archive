# How the run worked: Q157x2_43_157-2_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_43_157-2_213

Page: cote 157-2, scan 213. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:44 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-03 15:29:53 UTC  CROP  P01 P01_c01.jpg scan_box=631,106,755,173 size=700x378
2026-12-03 15:29:54 UTC  CROP  P02 P02_c01.jpg scan_box=479,179,555,258 size=673x700
2026-12-03 15:29:54 UTC  CROP  P03 P03_c01.jpg scan_box=672,255,883,322 size=700x222
2026-12-03 15:29:54 UTC  CROP  P05 P05_c01.jpg scan_box=268,529,583,631 size=700x227
2026-12-03 15:29:55 UTC  CROP  P06 P06_c01.jpg scan_box=515,584,690,669 size=700x340
2026-12-03 15:29:55 UTC  CROP  P06 P06_c02.jpg scan_box=796,552,1109,668 size=700x259
2026-12-03 15:29:55 UTC  CROP  P07 P07_c01.jpg scan_box=535,704,830,829 size=700x297
2026-12-03 15:29:56 UTC  CROP  P07 P07_c02.jpg scan_box=952,698,1302,792 size=700x188
2026-12-03 15:29:56 UTC  CROP  P08 P08_c01.jpg scan_box=591,903,953,1018 size=700x222
2026-12-03 15:29:56 UTC  CROP  P09 P09_c01.jpg scan_box=744,1163,871,1217 size=700x298
2026-12-03 15:29:56 UTC  CROP  P14 P14_c01.jpg scan_box=329,1868,468,1972 size=700x524
2026-12-03 15:29:56 UTC  CROP  P14 P14_c02.jpg scan_box=656,1854,881,1974 size=700x373
2026-12-03 15:29:57 UTC  CROP  P17 P17_c01.jpg scan_box=1536,2134,1652,2214 size=700x483
2026-12-03 15:29:57 UTC  CROP  P18 P18_c01.jpg scan_box=676,2218,815,2307 size=700x448
2026-12-03 15:29:57 UTC  CROP  P18 P18_c02.jpg scan_box=924,2216,1056,2310 size=700x498
2026-12-03 15:31:59 UTC  READINGS  places=11 letters=11 seen_sha256=218215e1e3bff0a0633424ab0ca3f2be3ed749383786af267d4a2902e4c43d4e
2026-12-03 15:33:30 UTC  CROP  X01 X01_c01.jpg scan_box=698,1318,1275,1432 size=700x138 on=G03
2026-12-03 15:36:16 UTC  APPLY  places=11 changed=9 page_sha256=e49ecc038d1b8a9bdedb2044afa9bf9637106773570eea4e81588f638c15e0fc answers_sha256=41e993d6f8f4805c39673cfc72ae7b14a9925d162cf32501815e810e66c5935a unknown_commands=0
2026-12-03 15:36:16 UTC  DONE  all conditions hold
2026-12-03 16:04:04 UTC  APPLY  places=11 changed=9 page_sha256=052616819d73f2ad80c691b17ef52b232ca40e9afae10a67ba5bb10703c0be05 answers_sha256=de44e63f18545db90fe92cf8f1b233023eaf5578ca3fcd8c91228816243788ac unknown_commands=0
2026-12-03 16:04:05 UTC  DONE  all conditions hold
2026-12-03 16:13:26 UTC  DONE  all conditions hold
```
