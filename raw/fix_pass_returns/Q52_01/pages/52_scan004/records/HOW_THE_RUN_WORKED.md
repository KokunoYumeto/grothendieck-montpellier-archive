# How the run worked: Q52_01_52_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_01_52_004

Page: cote 52, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:05 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-02 11:36:57 UTC  CROP  P02 P02_c01.jpg scan_box=258,189,415,274 size=700x379
2026-12-02 11:36:57 UTC  CROP  P04 P04_c01.jpg scan_box=1234,458,1370,562 size=700x535
2026-12-02 11:36:57 UTC  CROP  P07 P07_c01.jpg scan_box=810,661,984,735 size=700x298
2026-12-02 11:36:57 UTC  CROP  P08 P08_c01.jpg scan_box=896,851,1173,943 size=700x232
2026-12-02 11:36:57 UTC  CROP  P11 P11_c01.jpg scan_box=326,1239,515,1339 size=700x370
2026-12-02 11:36:58 UTC  CROP  P13 P13_c01.jpg scan_box=1015,1248,1106,1328 size=700x615
2026-12-02 11:36:58 UTC  CROP  P16 P16_c01.jpg scan_box=1231,1349,1553,1422 size=700x159
2026-12-02 11:36:58 UTC  CROP  P18 P18_c01.jpg scan_box=1241,1408,1588,1524 size=700x234
2026-12-02 11:36:58 UTC  CROP  P19 P19_c01.jpg scan_box=731,1681,876,1780 size=700x478
2026-12-02 11:36:58 UTC  CROP  P20 P20_c01.jpg scan_box=1280,1699,1405,1769 size=700x392
2026-12-02 11:36:58 UTC  CROP  P21 P21_c01.jpg scan_box=795,1752,1401,1872 size=700x139
2026-12-02 11:36:58 UTC  CROP  P23 P23_c01.jpg scan_box=1362,1959,1510,2032 size=700x345
2026-12-02 11:36:59 UTC  CROP  P24 P24_c01.jpg scan_box=1171,2035,1333,2104 size=700x298
2026-12-02 11:38:29 UTC  READINGS  places=13 letters=24 seen_sha256=4bd62ac11d81134dda7659b0025573c716dce4e8a0da2fa571a7e648095e90b1
2026-12-02 11:40:21 UTC  CROP  P21 P21_c02.jpg scan_box=1141,1753,1295,1823 size=700x318
2026-12-02 11:40:21 UTC  CROP  X01 X01_c01.jpg scan_box=295,563,535,645 size=700x239 on=G02
2026-12-02 11:40:22 UTC  CROP  X02 X02_c01.jpg scan_box=1236,1050,1497,1137 size=700x233 on=G03
2026-12-02 11:41:54 UTC  APPLY  places=13 changed=7 page_sha256=da6ac8bb731f1132c86137788fc536bf9a8f8120ce97776e8f71800cf194d482 answers_sha256=b2bc2eeed022997d0d7a9497009cfd9e341187948c49a5952f4309e22e072a67 unknown_commands=0
2026-12-02 11:41:54 UTC  DONE  all conditions hold
2026-12-02 12:14:08 UTC  DONE  all conditions hold
```
