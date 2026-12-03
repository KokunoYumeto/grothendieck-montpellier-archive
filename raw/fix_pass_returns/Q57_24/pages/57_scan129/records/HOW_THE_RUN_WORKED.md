# How the run worked: Q57_24_57_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_24_57_129

Page: cote 57, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:38:06 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-03 14:38:58 UTC  CROP  P01 P01_c01.jpg scan_box=677,581,1271,912 size=700x390
2026-12-03 14:38:58 UTC  CROP  P03 P03_c01.jpg scan_box=544,1684,1043,1821 size=700x192
2026-12-03 14:38:58 UTC  CROP  P05 P05_c01.jpg scan_box=442,1833,1269,1922 size=700x75
2026-12-03 14:38:59 UTC  CROP  P06 P06_c01.jpg scan_box=1294,1847,1402,1911 size=700x415
2026-12-03 14:38:59 UTC  CROP  P07 P07_c01.jpg scan_box=340,1932,718,2023 size=700x169
2026-12-03 14:38:59 UTC  CROP  P07 P07_c02.jpg scan_box=713,1932,896,2019 size=700x333
2026-12-03 14:38:59 UTC  CROP  P08 P08_c01.jpg scan_box=967,1900,1676,1993 size=700x92
2026-12-03 14:38:59 UTC  CROP  P10 P10_c01.jpg scan_box=1441,2075,1622,2166 size=700x352
2026-12-03 14:39:55 UTC  CROP  P03 P03_c02.jpg scan_box=1121,1665,1337,1745 size=700x259
2026-12-03 14:39:55 UTC  CROP  X01 X01_c01.jpg scan_box=813,2110,1003,2198 size=700x324 on=G03
2026-12-03 14:39:55 UTC  CROP  X02 X02_c01.jpg scan_box=1251,2102,1396,2159 size=700x275 on=G03
2026-12-03 14:40:32 UTC  READINGS  places=7 letters=14 seen_sha256=9008b463baaa92668a9d72067b302a89ced11ae6025a800d04d696a4c45dbb36
2026-12-03 14:42:39 UTC  CROP  X03 X03_c01.jpg scan_box=1074,1645,1349,1808 size=700x415 on=G02
2026-12-03 14:42:40 UTC  CROP-REFUSED  P01 used=12 cap=10
2026-12-03 14:45:00 UTC  APPLY  places=7 changed=8 page_sha256=8b24b2fe908a664adca24c09bc7e4a400472cec3ad75de28debcf2a2317469b6 answers_sha256=038dd5531f598d2a5188f223da619ea3502c0a7538fbfacba87b07954915e67b unknown_commands=0
2026-12-03 14:45:00 UTC  DONE  all conditions hold
2026-12-03 14:45:25 UTC  DONE  all conditions hold
```
