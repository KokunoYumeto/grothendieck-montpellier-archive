# How the run worked: Q93_35_93_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_35_93_229

Page: cote 93, scan 229. Written by tools/done.py from out/progress.log, 2026-12-02 19:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:02:08 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=14
2026-12-02 19:02:52 UTC  CROP  P03 P03_c01.jpg scan_box=623,687,795,775 size=700x358
2026-12-02 19:02:53 UTC  CROP  P04 P04_c01.jpg scan_box=847,742,1272,817 size=700x124
2026-12-02 19:02:53 UTC  CROP  P05 P05_c01.jpg scan_box=1390,774,1490,849 size=700x525
2026-12-02 19:02:53 UTC  CROP  P06 P06_c01.jpg scan_box=1484,773,1642,846 size=700x323
2026-12-02 19:02:53 UTC  CROP  P08 P08_c01.jpg scan_box=1405,889,1533,949 size=700x328
2026-12-02 19:02:53 UTC  CROP  P11 P11_c01.jpg scan_box=1514,1182,1592,1241 size=700x529
2026-12-02 19:02:54 UTC  CROP  P12 P12_c01.jpg scan_box=919,1725,1291,1818 size=700x175
2026-12-02 19:02:54 UTC  CROP  X01 X01_c01.jpg scan_box=734,316,1048,407 size=700x203 on=G02
2026-12-02 19:03:28 UTC  READINGS  places=7 letters=13 seen_sha256=a41f64df338bcfa11fc908c0021ef5bd19a39cf53560212b4d3aaede29b4eb92
2026-12-02 19:04:06 UTC  CROP  X02 X02_c01.jpg scan_box=782,1543,1240,1658 size=700x176 on=page.jpg
2026-12-02 19:05:02 UTC  APPLY  places=7 changed=2 page_sha256=6c36d52e31e8fd0e8e6bb5331d9d5893ec564bffa74e14b751fb027c589aa8ae answers_sha256=83e89c2a9a7e1274954c8410915f89a945dc0bd762c84e0adc62eb0b409f5679 unknown_commands=0
2026-12-02 19:05:02 UTC  DONE  all conditions hold
2026-12-02 19:15:10 UTC  DONE  all conditions hold
```
