# How the run worked: Q157x2_36_157-2_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_36_157-2_181

Page: cote 157-2, scan 181. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:31 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=33
2026-12-03 15:45:38 UTC  CROP  P01 P01_c01.jpg scan_box=774,91,877,159 size=700x462
2026-12-03 15:45:38 UTC  CROP  P02 P02_c01.jpg scan_box=600,156,694,233 size=700x573
2026-12-03 15:45:39 UTC  CROP  P03 P03_c01.jpg scan_box=718,167,841,233 size=700x376
2026-12-03 15:45:39 UTC  CROP  P04 P04_c01.jpg scan_box=262,241,505,327 size=700x248
2026-12-03 15:45:39 UTC  CROP  P06 P06_c01.jpg scan_box=677,295,1299,417 size=700x137
2026-12-03 15:45:40 UTC  CROP  P07 P07_c01.jpg scan_box=1065,394,1258,463 size=700x250
2026-12-03 15:45:40 UTC  CROP  P11 P11_c01.jpg scan_box=833,631,947,740 size=700x669
2026-12-03 15:45:40 UTC  CROP  P12 P12_c01.jpg scan_box=969,635,1081,728 size=700x581
2026-12-03 15:45:40 UTC  CROP  P21 P21_c01.jpg scan_box=857,1116,1539,1249 size=700x137
2026-12-03 15:45:41 UTC  CROP  P27 P27_c01.jpg scan_box=1090,1824,1173,1891 size=700x565
2026-12-03 15:45:41 UTC  CROP  P28 P28_c01.jpg scan_box=290,1923,552,2037 size=700x305
2026-12-03 15:45:41 UTC  CROP  P30 P30_c01.jpg scan_box=1293,1961,1476,2028 size=700x256
2026-12-03 15:45:41 UTC  CROP  P32 P32_c01.jpg scan_box=304,2137,1107,2240 size=700x90
2026-12-03 15:45:42 UTC  CROP  P33 P33_c01.jpg scan_box=666,2203,806,2296 size=700x465
2026-12-03 15:46:39 UTC  READINGS  places=14 letters=14 seen_sha256=b41969569579472bd43e1b64d3e316ead3db851a2f663c8938d8cd0d8816418c
2026-12-03 15:49:34 UTC  CROP  X01 X01_c01.jpg scan_box=444,2000,817,2093 size=700x175 on=G04
2026-12-03 15:51:29 UTC  APPLY  places=14 changed=9 page_sha256=b8b30a1d5eb448291f99d05478547af10909567ee3b6128007a7c844c143c802 answers_sha256=bfc876f78a91bd017da1ec34bda142afdbbd6c2d047e20a184dce9b861f7ace4 unknown_commands=0
2026-12-03 15:51:29 UTC  DONE  all conditions hold
2026-12-03 16:03:12 UTC  DONE  all conditions hold
```
