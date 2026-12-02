# How the run worked: Q134x2_11_134-2_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_11_134-2_036

Page: cote 134-2, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:40 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=46
2026-12-02 12:27:12 UTC  CROP  P03 P03_c01.jpg scan_box=641,251,749,299 size=700x311
2026-12-02 12:27:12 UTC  CROP  P04 P04_c01.jpg scan_box=230,269,578,352 size=700x167
2026-12-02 12:27:13 UTC  CROP  P06 P06_c01.jpg scan_box=889,301,1087,357 size=700x198
2026-12-02 12:27:13 UTC  CROP  P11 P11_c01.jpg scan_box=231,561,446,626 size=700x212
2026-12-02 12:27:13 UTC  CROP  P28 P28_c01.jpg scan_box=575,1393,788,1467 size=700x243
2026-12-02 12:27:13 UTC  CROP  P44 P44_c01.jpg scan_box=1237,2014,1344,2075 size=700x399
2026-12-02 12:28:09 UTC  READINGS  places=6 letters=6 seen_sha256=9d58a517195ab7756dd19f575909b0d2d76b61873b08c43fb212d53d25f7b8ee
2026-12-02 12:29:41 UTC  CROP  X01 X01_c01.jpg scan_box=30,1607,228,1767 size=700x566 on=G05
2026-12-02 12:29:42 UTC  CROP  P18 P18_c01.jpg scan_box=1108,886,1215,953 size=700x438 on=G02
2026-12-02 12:29:43 UTC  CROP  P46 P46_c01.jpg scan_box=670,2220,836,2273 size=700x223 on=G07
2026-12-02 12:31:18 UTC  APPLY  places=6 changed=6 page_sha256=6ccce71c28a90c399f3f1d6be7ef269fe9c63bc78ee5a1b17b1f84a55a8e226d answers_sha256=51e53a77064f9429420c3a22702e20072345cfa7b5fc8aa9ef2ab8c85434d255 unknown_commands=0
2026-12-02 12:31:18 UTC  DONE  all conditions hold
2026-12-02 12:54:11 UTC  CROP  X02 X02_c01.jpg scan_box=37,267,233,423 size=700x557 on=G01
2026-12-02 12:54:11 UTC  CROP  X03 X03_c01.jpg scan_box=34,1932,294,2148 size=700x582 on=G06
2026-12-02 12:54:57 UTC  APPLY  places=6 changed=8 page_sha256=dfc8cc6d2ea653ec58ebdb153f6d2d5e45caa74c3207455e5df2d780aa007da6 answers_sha256=51e53a77064f9429420c3a22702e20072345cfa7b5fc8aa9ef2ab8c85434d255 unknown_commands=0
2026-12-02 12:54:57 UTC  DONE  all conditions hold
2026-12-02 13:05:22 UTC  DONE  all conditions hold
```
