# How the run worked: Q142s_07_142_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_07_142_052

Page: cote 142, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:29 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-02 15:58:50 UTC  CROP  P01 P01_c01.jpg scan_box=814,16,872,78 size=655x700
2026-12-02 15:58:50 UTC  CROP  P06 P06_c01.jpg scan_box=1204,585,1306,661 size=700x522
2026-12-02 15:58:50 UTC  CROP  P14 P14_c01.jpg scan_box=855,803,1301,1021 size=700x342
2026-12-02 15:58:51 UTC  CROP  P14 P14_c02.jpg scan_box=1329,808,1665,1023 size=700x448
2026-12-02 15:58:51 UTC  CROP  P15 P15_c01.jpg scan_box=71,895,312,1096 size=700x584 on=G03
2026-12-02 15:58:51 UTC  CROP  P23 P23_c01.jpg scan_box=1079,1071,1341,1149 size=700x208
2026-12-02 15:58:51 UTC  CROP  P25 P25_c01.jpg scan_box=1069,1118,1574,1243 size=700x173
2026-12-02 15:58:51 UTC  CROP  P30 P30_c01.jpg scan_box=448,1584,929,1784 size=700x291
2026-12-02 15:58:52 UTC  CROP  P30 P30_c02.jpg scan_box=924,1594,1631,1782 size=700x186
2026-12-02 15:58:52 UTC  CROP  P31 P31_c01.jpg scan_box=852,1884,932,1987 size=544x700
2026-12-02 15:58:52 UTC  CROP  P36 P36_c01.jpg scan_box=1335,835,1664,1017 size=700x387 on=G02
2026-12-02 15:58:52 UTC  CROP  X01 X01_c01.jpg scan_box=50,585,283,899 size=519x700 on=G02
2026-12-02 15:58:52 UTC  CROP  X02 X02_c01.jpg scan_box=434,211,1089,399 size=700x201 on=page.jpg
2026-12-02 16:00:18 UTC  CROP  P34 P34_c01.jpg scan_box=491,2095,948,2215 size=700x184 on=G04
2026-12-02 16:00:18 UTC  CROP  P18 P18_c01.jpg scan_box=119,957,174,1019 size=621x700 on=G03
2026-12-02 16:01:19 UTC  READINGS  places=10 letters=12 seen_sha256=1501c8fed94b92650b2dfa121403350237ab968d55bf09c4e5994ccfbcb41ffb
2026-12-02 16:04:39 UTC  APPLY  places=10 changed=3 page_sha256=e70c7e2c88f4c2e3d3205ab8c0345e9ca7b7eab9c9b7c2044bc8b339d02848d4 answers_sha256=d6cc1a3f4837a1c2f6f9e555569a8648189871a42529c4a552257215c2bada39 unknown_commands=0
2026-12-02 16:04:39 UTC  DONE  all conditions hold
```
