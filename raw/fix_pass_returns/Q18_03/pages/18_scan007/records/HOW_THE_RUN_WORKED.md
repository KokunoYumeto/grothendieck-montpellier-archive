# How the run worked: Q18_03_18_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_03_18_007

Page: cote 18, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:22 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=23
2026-12-02 09:00:35 UTC  CROP  P01 P01_c01.jpg scan_box=554,113,724,199 size=700x354
2026-12-02 09:00:35 UTC  CROP  P01 P01_c02.jpg scan_box=837,136,997,262 size=700x551
2026-12-02 09:00:36 UTC  CROP  P01 P01_c03.jpg scan_box=553,244,723,325 size=700x334
2026-12-02 09:00:36 UTC  CROP  P02 P02_c01.jpg scan_box=201,324,575,385 size=700x114
2026-12-02 09:00:37 UTC  CROP  P04 P04_c01.jpg scan_box=554,611,631,660 size=700x445
2026-12-02 09:00:37 UTC  CROP  P05 P05_c01.jpg scan_box=1206,609,1527,670 size=700x133
2026-12-02 09:00:37 UTC  CROP  P08 P08_c01.jpg scan_box=655,725,1098,805 size=700x126
2026-12-02 09:00:38 UTC  CROP  P10 P10_c01.jpg scan_box=200,961,473,1010 size=700x126
2026-12-02 09:00:38 UTC  CROP  P11 P11_c01.jpg scan_box=1543,1036,1609,1096 size=700x636
2026-12-02 09:00:38 UTC  CROP  P12 P12_c01.jpg scan_box=811,1091,1117,1158 size=700x153
2026-12-02 09:00:39 UTC  CROP  P13 P13_c01.jpg scan_box=240,1238,551,1304 size=700x149
2026-12-02 09:00:39 UTC  CROP  P15 P15_c01.jpg scan_box=1035,1213,1624,1270 size=700x68
2026-12-02 09:00:40 UTC  CROP  P16 P16_c01.jpg scan_box=531,1375,695,1590 size=534x700
2026-12-02 09:00:40 UTC  CROP  P16 P16_c02.jpg scan_box=818,1427,882,1526 size=453x700
2026-12-02 09:00:41 UTC  CROP  P17 P17_c01.jpg scan_box=194,1593,434,1650 size=700x166
2026-12-02 09:00:41 UTC  CROP  P18 P18_c01.jpg scan_box=649,1673,737,1719 size=700x366
2026-12-02 09:00:41 UTC  CROP  P21 P21_c01.jpg scan_box=1360,1747,1411,1795 size=700x659
2026-12-02 09:01:47 UTC  READINGS  places=15 letters=28 seen_sha256=10445edc73afc21fe7b0a8dc111c8a2a3d1fe55bd7898fa364f404e1503b4aca
2026-12-02 09:02:40 UTC  CROP  X01 X01_c01.jpg scan_box=1152,835,1340,869 size=700x127 on=G03
2026-12-02 09:02:56 UTC  CROP  X01 X01_c02.jpg scan_box=965,835,1157,870 size=700x128 on=G03
2026-12-02 09:04:06 UTC  APPLY  places=15 changed=7 page_sha256=fb2eecc25ea0a474c7b78ea187ecb40154fdd44781061f9e08692498ac1dcf3e answers_sha256=63908634dc50d1e16871017fb52963eac8c994bd1f708f64a918ba95522d1b45 unknown_commands=0
2026-12-02 09:04:06 UTC  DONE  all conditions hold
2026-12-02 09:41:25 UTC  APPLY  places=15 changed=7 page_sha256=fb2eecc25ea0a474c7b78ea187ecb40154fdd44781061f9e08692498ac1dcf3e answers_sha256=63908634dc50d1e16871017fb52963eac8c994bd1f708f64a918ba95522d1b45 unknown_commands=0
2026-12-02 09:41:26 UTC  DONE  all conditions hold
2026-12-02 09:43:44 UTC  DONE  all conditions hold
```
