# How the run worked: Q134x2_11_134-2_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_11_134-2_039

Page: cote 134-2, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:53 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-02 12:48:16 UTC  CROP  P02 P02_c01.jpg scan_box=987,1187,1144,1239 size=700x232
2026-12-02 12:48:16 UTC  CROP  P05 P05_c01.jpg scan_box=1566,1350,1663,1419 size=700x498
2026-12-02 12:48:17 UTC  CROP  P08 P08_c01.jpg scan_box=1561,1458,1666,1514 size=700x373
2026-12-02 12:48:17 UTC  CROP  P08 P08_c02.jpg scan_box=154,1504,321,1553 size=700x205
2026-12-02 12:48:18 UTC  CROP  P09 P09_c01.jpg scan_box=1548,1565,1658,1612 size=700x299
2026-12-02 12:48:18 UTC  CROP  P11 P11_c01.jpg scan_box=170,1770,324,1819 size=700x223
2026-12-02 12:48:18 UTC  CROP  P16 P16_c01.jpg scan_box=1453,2096,1658,2145 size=700x167
2026-12-02 12:49:08 UTC  READINGS  places=7 letters=14 seen_sha256=3411744b1145ad9895f635f9bd06c4de11b654bb369b5a6bce68ae38260db418
2026-12-02 12:50:01 UTC  CROP  X01 X01_c01.jpg scan_box=1419,1668,1566,1723 size=700x262 on=G04
2026-12-02 12:50:01 UTC  CROP  X02 X02_c01.jpg scan_box=700,1811,867,1935 size=700x520 on=G04
2026-12-02 12:51:14 UTC  APPLY  places=7 changed=2 page_sha256=1c07ed632f927e24c9528234f7a0529141fad12f75fba9275f96958ccd15a098 answers_sha256=4948afd5bb4b659d2e5962309c6a17fa8fa7060ca52308736a3e102431246eca unknown_commands=0
2026-12-02 12:51:14 UTC  DONE  all conditions hold
2026-12-02 12:54:58 UTC  APPLY  places=7 changed=2 page_sha256=f4548b11cd38823622e533804ae1674fca44ed74c9f3c02d08af48accdc4348c answers_sha256=4948afd5bb4b659d2e5962309c6a17fa8fa7060ca52308736a3e102431246eca unknown_commands=0
2026-12-02 12:54:59 UTC  DONE  all conditions hold
2026-12-02 13:05:23 UTC  DONE  all conditions hold
```
