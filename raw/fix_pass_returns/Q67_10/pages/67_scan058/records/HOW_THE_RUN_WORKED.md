# How the run worked: Q67_10_67_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_10_67_058

Page: cote 67, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:28 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-02 12:36:22 UTC  CROP  P01 P01_c01.jpg scan_box=399,164,677,265 size=700x254
2026-12-02 12:36:22 UTC  CROP  P02 P02_c01.jpg scan_box=692,261,930,366 size=700x309
2026-12-02 12:36:22 UTC  CROP  P04 P04_c01.jpg scan_box=1021,616,1270,707 size=700x256
2026-12-02 12:36:22 UTC  CROP  P05 P05_c01.jpg scan_box=1342,722,1458,786 size=700x386
2026-12-02 12:36:23 UTC  CROP  P06 P06_c01.jpg scan_box=815,950,1020,1071 size=700x413
2026-12-02 12:36:23 UTC  CROP  P07 P07_c01.jpg scan_box=1421,1155,1565,1236 size=700x394
2026-12-02 12:36:23 UTC  CROP  P08 P08_c01.jpg scan_box=331,1444,585,1528 size=700x231
2026-12-02 12:36:23 UTC  CROP  P10 P10_c01.jpg scan_box=596,1535,903,1623 size=700x201
2026-12-02 12:36:24 UTC  CROP  P11 P11_c01.jpg scan_box=388,1741,629,1875 size=700x389
2026-12-02 12:36:24 UTC  CROP  P12 P12_c01.jpg scan_box=488,1758,848,1889 size=700x255 on=G04
2026-12-02 12:36:24 UTC  CROP  P13 P13_c01.jpg scan_box=1051,1724,1311,1825 size=700x272
2026-12-02 12:36:24 UTC  CROP  P14 P14_c01.jpg scan_box=551,2143,801,2227 size=700x235
2026-12-02 12:37:23 UTC  READINGS  places=12 letters=23 seen_sha256=3735ccc5ee492361ca6e37a2d4b1d0e6fa2539b5994057ee102a4580ffdd1c8e
2026-12-02 12:38:35 UTC  APPLY  places=12 changed=4 page_sha256=4cbb93a7b39081292f332c0aaf1a4baf026152d31d2fce7d9bce72e91ec2e5ff answers_sha256=1bedd3ac5d4630b1eb5eae97c28a08413db3690c7e046ac425f3909106b19f83 unknown_commands=0
2026-12-02 12:38:35 UTC  DONE  all conditions hold
2026-12-02 12:57:28 UTC  DONE  all conditions hold
2026-12-02 13:02:41 UTC  DONE  all conditions hold
```
