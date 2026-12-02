# How the run worked: Q10s_08_10_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_08_10_121

Page: cote 10, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:58 UTC  PLACES  places=13 pictures=8 his=1 placed_by_map=40
2026-12-02 15:46:00 UTC  CROP  P05 P05_c01.jpg scan_box=1325,369,1469,438 size=700x335
2026-12-02 15:46:00 UTC  CROP  P07 P07_c01.jpg scan_box=950,526,1068,574 size=700x285
2026-12-02 15:46:00 UTC  CROP  P09 P09_c01.jpg scan_box=936,656,1007,718 size=700x611
2026-12-02 15:46:00 UTC  CROP  P11 P11_c01.jpg scan_box=651,770,1144,836 size=700x94
2026-12-02 15:46:01 UTC  CROP  P13 P13_c01.jpg scan_box=912,1013,1037,1066 size=700x297
2026-12-02 15:46:01 UTC  CROP  P19 P19_c01.jpg scan_box=1521,1156,1565,1211 size=560x700
2026-12-02 15:46:01 UTC  CROP  P21 P21_c01.jpg scan_box=1026,1234,1118,1283 size=700x373
2026-12-02 15:46:01 UTC  CROP  P32 P32_c01.jpg scan_box=461,1542,784,1677 size=700x293
2026-12-02 15:46:01 UTC  CROP  P33 P33_c01.jpg scan_box=807,1545,1240,1676 size=700x212
2026-12-02 15:46:02 UTC  CROP  P33 P33_c02.jpg scan_box=1217,1549,1662,1679 size=700x204
2026-12-02 15:46:02 UTC  CROP  P35 P35_c01.jpg scan_box=1471,1650,1585,1715 size=700x399
2026-12-02 15:46:02 UTC  CROP  P37 P37_c01.jpg scan_box=650,1719,702,1779 size=607x700
2026-12-02 15:46:02 UTC  CROP  P38 P38_c01.jpg scan_box=712,1793,776,1858 size=689x700
2026-12-02 15:46:02 UTC  CROP  P42 P42_c01.jpg scan_box=11,1458,260,1815 size=488x700 on=G06
2026-12-02 15:47:33 UTC  READINGS  places=13 letters=14 seen_sha256=ecfd8a9602b6bfeb8c581d0345fa3c6b13bbe6c21a61dbacdce99a82a9288d7a
2026-12-02 15:48:46 UTC  CROP  P33 P33_c03.jpg scan_box=846,1536,984,1592 size=700x284
2026-12-02 15:50:30 UTC  APPLY  places=13 changed=8 page_sha256=700899e497855b16ba92682583bdb71cad4df639dd4757ffbaa4ef0726cb0ab0 answers_sha256=9df58621b07857080a9327d5f4ad8e7e123b1de4b418afd6ca89805b2bddb1e0 unknown_commands=0
2026-12-02 15:50:30 UTC  DONE  all conditions hold
```
