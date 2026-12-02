# How the run worked: Q39_04_39_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_04_39_020

Page: cote 39, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:51 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-02 19:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=830,49,1113,162 size=700x280
2026-12-02 19:27:35 UTC  CROP  P01 P01_c02.jpg scan_box=705,226,1092,320 size=700x170
2026-12-02 19:27:36 UTC  CROP  P02 P02_c01.jpg scan_box=874,1247,1132,1375 size=700x347
2026-12-02 19:27:36 UTC  CROP  P03 P03_c01.jpg scan_box=945,1506,1324,1618 size=700x207
2026-12-02 19:27:36 UTC  CROP  P04 P04_c01.jpg scan_box=323,1643,711,1722 size=700x143 on=G03
2026-12-02 19:27:37 UTC  CROP  P05 P05_c01.jpg scan_box=789,1689,983,1817 size=700x462
2026-12-02 19:27:37 UTC  CROP  P05 P05_c02.jpg scan_box=1031,1682,1128,1758 size=700x548
2026-12-02 19:27:37 UTC  CROP  P06 P06_c01.jpg scan_box=757,1835,918,1894 size=700x257
2026-12-02 19:27:37 UTC  CROP  P07 P07_c01.jpg scan_box=1095,1798,1270,1868 size=700x280
2026-12-02 19:27:38 UTC  CROP  P07 P07_c02.jpg scan_box=1290,1771,1436,1856 size=700x408
2026-12-02 19:29:25 UTC  CROP  P01 P01_c03.jpg scan_box=560,309,1096,389 size=700x104
2026-12-02 19:31:53 UTC  READINGS  places=7 letters=14 seen_sha256=9cc70b00ffc3c833f32be56dfa521c4c8819e38473a9c7abbdd06a565f6940e6
2026-12-02 19:42:05 UTC  APPLY  places=7 changed=4 page_sha256=f9b6dfacd6b6731fd1726b91e5c5e663ceb257a25c1a700713af5e7725d0672a answers_sha256=eab1b1ef800178c5139002e1610b04150f34ced348b02dc95bc8c383b5d0a33b unknown_commands=0
2026-12-02 19:42:05 UTC  DONE  all conditions hold
2026-12-02 19:42:41 UTC  DONE  all conditions hold
```
