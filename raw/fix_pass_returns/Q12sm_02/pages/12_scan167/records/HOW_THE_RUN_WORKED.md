# How the run worked: Q12sm_02_12_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12sm_02_12_167

Page: cote 12, scan 167. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:45 UTC  PLACES  places=7 pictures=5 his=1 placed_by_map=12
2026-12-02 15:43:39 UTC  CROP  P01 P01_c01.jpg scan_box=650,85,802,150 size=700x299
2026-12-02 15:43:39 UTC  CROP  P03 P03_c01.jpg scan_box=211,444,762,537 size=700x118
2026-12-02 15:43:39 UTC  CROP  P04 P04_c01.jpg scan_box=1389,418,1538,488 size=700x329
2026-12-02 15:43:39 UTC  CROP  P08 P08_c01.jpg scan_box=1227,870,1604,1082 size=700x394
2026-12-02 15:43:40 UTC  CROP  P09 P09_c01.jpg scan_box=763,1585,994,1688 size=700x312
2026-12-02 15:43:40 UTC  CROP  P09 P09_c02.jpg scan_box=1004,1564,1201,1664 size=700x355
2026-12-02 15:43:40 UTC  CROP  P11 P11_c01.jpg scan_box=993,1613,1703,1744 size=700x129
2026-12-02 15:43:40 UTC  CROP  P12 P12_c01.jpg scan_box=1459,1731,1662,1816 size=700x293
2026-12-02 15:43:40 UTC  CROP  X01 X01_c01.jpg scan_box=441,2017,643,2123 size=700x367 on=G05
2026-12-02 15:44:39 UTC  READINGS  places=7 letters=8 seen_sha256=09691da83fb85520b990816b3b3d5da50d94dd19ab050b55874589865dbce778
2026-12-02 15:46:19 UTC  APPLY  places=7 changed=6 page_sha256=13ad32b2c3b13658966f406d19cfa860565fd34818231b29c583fde9d11a156d answers_sha256=62b7211d79cffd7ad7411e3006726d5c915257c3681158b74fd3d75bde5cf43c unknown_commands=0
2026-12-02 15:46:19 UTC  DONE  all conditions hold
```
