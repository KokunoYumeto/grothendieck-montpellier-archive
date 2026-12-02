# How the run worked: Q102_02_102_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_02_102_014

Page: cote 102, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:39:29 UTC  PLACES  places=14 pictures=1 his=0 placed_by_map=0
2026-12-02 09:40:40 UTC  CROP  P01 P01_c01.jpg scan_box=179,99,400,202 size=700x326 on=page.jpg
2026-12-02 09:40:41 UTC  CROP  P01 P01_c02.jpg scan_box=583,49,1259,149 size=700x104 on=page.jpg
2026-12-02 09:40:41 UTC  CROP  P02 P02_c01.jpg scan_box=858,202,1041,309 size=700x409 on=page.jpg
2026-12-02 09:40:41 UTC  CROP  P03 P03_c01.jpg scan_box=900,198,1167,309 size=700x291 on=page.jpg
2026-12-02 09:40:41 UTC  CROP  P04 P04_c01.jpg scan_box=1247,190,1514,297 size=700x281 on=page.jpg
2026-12-02 09:40:41 UTC  CROP  P05 P05_c01.jpg scan_box=1247,270,1568,351 size=700x177 on=page.jpg
2026-12-02 09:40:42 UTC  CROP  P06 P06_c01.jpg scan_box=1338,266,1583,355 size=700x254 on=page.jpg
2026-12-02 09:40:42 UTC  CROP  P07 P07_c01.jpg scan_box=903,278,1201,408 size=700x305 on=page.jpg
2026-12-02 09:40:42 UTC  CROP  P08 P08_c01.jpg scan_box=938,308,1564,416 size=700x121 on=page.jpg
2026-12-02 09:40:42 UTC  CROP  P09 P09_c01.jpg scan_box=1251,331,1514,423 size=700x245 on=page.jpg
2026-12-02 09:40:42 UTC  CROP  P10 P10_c01.jpg scan_box=694,518,1159,618 size=700x151 on=page.jpg
2026-12-02 09:40:43 UTC  CROP  P11 P11_c01.jpg scan_box=705,587,1205,682 size=700x133 on=page.jpg
2026-12-02 09:40:43 UTC  CROP  P12 P12_c01.jpg scan_box=895,932,1005,1018 size=700x547
2026-12-02 09:40:43 UTC  CROP  P13 P13_c01.jpg scan_box=234,898,433,980 size=700x288
2026-12-02 09:40:43 UTC  CROP  P14 P14_c01.jpg scan_box=194,998,462,1235 size=700x619 on=page.jpg
2026-12-02 09:41:37 UTC  CROP  P14 P14_c02.jpg scan_box=331,1113,427,1228 size=584x700 on=page.jpg
2026-12-02 09:42:06 UTC  READINGS  places=14 letters=28 seen_sha256=a293989a19c9937a2d2f2606f7a4a29c77b869f776de56715b4b0be1b277aaae
2026-12-02 09:43:07 UTC  CROP  P11 P11_c02.jpg scan_box=549,564,706,648 size=700x375 on=page.jpg
2026-12-02 09:43:07 UTC  CROP  X01 X01_c01.jpg scan_box=1045,1109,1396,1216 size=700x213 on=page.jpg
2026-12-02 09:45:41 UTC  APPLY  places=14 changed=6 page_sha256=f65a9363d231f48cf7da9591ed532f190481ea23adf39f2c8c89610324a883b8 answers_sha256=514b0ebdb6fa186abbedb7de5c80adbf34a2ab5566f2c65366392f56cba3c5f7 unknown_commands=0
2026-12-02 09:45:41 UTC  DONE  all conditions hold
2026-12-02 09:48:23 UTC  DONE  all conditions hold
2026-12-02 09:53:02 UTC  DONE  all conditions hold
```
