# How the run worked: Q23_01_23_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_01_23_020

Page: cote 23, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:09 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-02 12:35:34 UTC  CROP  P04 P04_c01.jpg scan_box=610,581,872,681 size=700x267
2026-12-02 12:35:34 UTC  CROP  P04 P04_c02.jpg scan_box=1039,574,1301,689 size=700x307
2026-12-02 12:35:34 UTC  CROP  P05 P05_c01.jpg scan_box=1088,710,1468,798 size=700x162
2026-12-02 12:35:34 UTC  CROP  P06 P06_c01.jpg scan_box=586,763,1170,895 size=700x158
2026-12-02 12:35:34 UTC  CROP  P08 P08_c01.jpg scan_box=980,819,1210,909 size=700x274
2026-12-02 12:35:34 UTC  CROP  P11 P11_c01.jpg scan_box=1146,972,1624,1099 size=700x186 on=page.jpg
2026-12-02 12:35:35 UTC  CROP  P12 P12_c01.jpg scan_box=1108,1128,1406,1224 size=700x226
2026-12-02 12:35:35 UTC  CROP  P13 P13_c01.jpg scan_box=475,1236,639,1313 size=700x329
2026-12-02 12:35:35 UTC  CROP  P16 P16_c01.jpg scan_box=1182,1439,1497,1545 size=700x236 on=G04
2026-12-02 12:35:35 UTC  CROP  P18 P18_c01.jpg scan_box=1225,1696,1341,1785 size=700x537
2026-12-02 12:35:35 UTC  CROP  P20 P20_c01.jpg scan_box=475,1907,745,1989 size=700x213
2026-12-02 12:35:36 UTC  CROP  P21 P21_c01.jpg scan_box=957,1902,1406,1990 size=700x137
2026-12-02 12:35:36 UTC  CROP  P24 P24_c01.jpg scan_box=1203,2064,1443,2141 size=700x225
2026-12-02 12:36:58 UTC  READINGS  places=12 letters=24 seen_sha256=1643f0cc18815195cdc005364434257841abc50f5e004b104b5e1782fb3e8b4c
2026-12-02 12:39:07 UTC  CROP  P12 P12_c02.jpg scan_box=386,1099,471,1167 size=700x560
2026-12-02 12:40:29 UTC  APPLY  places=12 changed=6 page_sha256=2b8d9936e7ce6f8c8fedf85ef423a3df8bdf5d62fb95ad8861216911e668cb2b answers_sha256=6af4e059772ee299fb998a53c32aea943285b6133d30a543163c9c62167a8325 unknown_commands=0
2026-12-02 12:40:30 UTC  DONE  all conditions hold
2026-12-02 13:00:21 UTC  DONE  all conditions hold
```
