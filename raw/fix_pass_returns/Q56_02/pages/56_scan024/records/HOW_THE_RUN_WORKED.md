# How the run worked: Q56_02_56_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_02_56_024

Page: cote 56, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:15 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-02 12:32:19 UTC  CROP  P02 P02_c01.jpg scan_box=264,219,742,309 size=700x132 on=G01
2026-12-02 12:32:19 UTC  CROP  P03 P03_c01.jpg scan_box=332,368,913,462 size=700x113 on=G01
2026-12-02 12:32:20 UTC  CROP  P04 P04_c01.jpg scan_box=329,487,744,659 size=700x290 on=G02
2026-12-02 12:32:20 UTC  CROP  P04 P04_c02.jpg scan_box=763,464,1135,643 size=700x337 on=G02
2026-12-02 12:32:20 UTC  CROP  P05 P05_c01.jpg scan_box=375,734,783,869 size=700x232 on=G03
2026-12-02 12:32:20 UTC  CROP  P06 P06_c01.jpg scan_box=694,866,1182,1115 size=700x357 on=G03
2026-12-02 12:32:20 UTC  CROP  P06 P06_c02.jpg scan_box=1164,848,1580,1083 size=700x395 on=G03
2026-12-02 12:32:21 UTC  CROP  P07 P07_c01.jpg scan_box=368,1152,612,1272 size=700x344 on=G03
2026-12-02 12:32:21 UTC  CROP  P08 P08_c01.jpg scan_box=372,1276,743,1671 size=657x700 on=G04
2026-12-02 12:32:21 UTC  CROP  P09 P09_c01.jpg scan_box=912,1271,1364,1626 size=700x550 on=G04
2026-12-02 12:32:21 UTC  CROP  P09 P09_c02.jpg scan_box=1373,1237,1660,1793 size=361x700 on=G04
2026-12-02 12:32:21 UTC  CROP  P10 P10_c01.jpg scan_box=439,1758,824,1867 size=700x198 on=G04
2026-12-02 12:32:22 UTC  CROP  P11 P11_c01.jpg scan_box=217,1858,928,2115 size=700x253 on=G04
2026-12-02 12:32:22 UTC  CROP  P11 P11_c02.jpg scan_box=927,1837,1405,2104 size=700x391 on=G04
2026-12-02 12:32:22 UTC  CROP  P13 P13_c01.jpg scan_box=822,1640,1394,1860 size=700x269 on=G04
2026-12-02 12:32:22 UTC  CROP  X01 X01_c01.jpg scan_box=469,82,693,161 size=700x247 on=G01
2026-12-02 12:33:45 UTC  CROP  P13 P13_c02.jpg scan_box=1154,1636,1389,1810 size=700x518 on=G04
2026-12-02 12:35:01 UTC  READINGS  places=11 letters=22 seen_sha256=426a21d91b627bf2e4f5e2ae0a1e65d61cd588ea4f661566473a4513029b2187
2026-12-02 12:42:38 UTC  APPLY  places=11 changed=10 page_sha256=bf66e2c81f230f96b1d814377df07d8051f656fe68c1cceff9117d58e8df35fd answers_sha256=b6aee4119766c114b27a9dadca1d72040ed08fc90f5277bea80fa0423dc8e9ff unknown_commands=2
2026-12-02 12:42:38 UTC  DONE  all conditions hold
2026-12-02 13:07:12 UTC  DONE  all conditions hold
```
