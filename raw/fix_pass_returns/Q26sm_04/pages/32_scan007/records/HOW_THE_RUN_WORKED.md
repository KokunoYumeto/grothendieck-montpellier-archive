# How the run worked: Q26sm_04_32_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q26sm_04_32_007

Page: cote 32, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:08 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=18
2026-12-02 15:54:12 UTC  CROP  P02 P02_c01.jpg scan_box=1059,511,1243,571 size=700x228
2026-12-02 15:54:12 UTC  CROP  P03 P03_c01.jpg scan_box=824,554,905,625 size=700x614
2026-12-02 15:54:12 UTC  CROP  P06 P06_c01.jpg scan_box=1075,986,1175,1055 size=700x483
2026-12-02 15:54:13 UTC  CROP  P10 P10_c01.jpg scan_box=591,1272,733,1340 size=700x335
2026-12-02 15:54:13 UTC  CROP  P12 P12_c01.jpg scan_box=1049,1550,1144,1618 size=700x501
2026-12-02 15:54:13 UTC  CROP  P13 P13_c01.jpg scan_box=510,1620,574,1688 size=659x700
2026-12-02 15:54:13 UTC  CROP  P14 P14_c01.jpg scan_box=1056,1659,1213,1770 size=700x495
2026-12-02 15:54:13 UTC  CROP  P14 P14_c02.jpg scan_box=1291,1683,1472,1764 size=700x313
2026-12-02 15:54:13 UTC  CROP  P15 P15_c01.jpg scan_box=1304,1764,1374,1828 size=700x640
2026-12-02 15:54:14 UTC  CROP  P18 P18_c01.jpg scan_box=523,1970,617,2041 size=700x529
2026-12-02 15:55:44 UTC  READINGS  places=9 letters=10 seen_sha256=9d401dce0c27da4692e0cac6c6dc9965eb7b83b7d863f90d18ec8a31dc033238
2026-12-02 15:56:19 UTC  CROP  X01 X01_c01.jpg scan_box=878,1763,1045,1828 size=700x272 on=G05
2026-12-02 15:58:23 UTC  APPLY  places=9 changed=8 page_sha256=e092fd9ac4ac49cc2a1ebf0c202d2665279d3a44a8c200e052899619f96ae1bc answers_sha256=36d055671b1253b65d51d9d3c37a2ee5fbaf6be37d905c85a34a0f887eb21af3 unknown_commands=0
2026-12-02 15:58:23 UTC  DONE  all conditions hold
```
