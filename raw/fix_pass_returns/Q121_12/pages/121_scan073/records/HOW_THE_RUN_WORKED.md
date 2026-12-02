# How the run worked: Q121_12_121_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_12_121_073

Page: cote 121, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:02 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=23
2026-12-02 09:44:47 UTC  CROP  P01 P01_c01.jpg scan_box=229,142,518,244 size=700x247
2026-12-02 09:44:47 UTC  CROP  P06 P06_c01.jpg scan_box=1369,329,1490,389 size=700x347
2026-12-02 09:44:47 UTC  CROP  P09 P09_c01.jpg scan_box=1567,429,1672,514 size=700x567
2026-12-02 09:44:47 UTC  CROP  P16 P16_c01.jpg scan_box=636,1058,772,1187 size=700x664
2026-12-02 09:44:47 UTC  CROP  P17 P17_c01.jpg scan_box=724,1060,839,1186 size=639x700
2026-12-02 09:44:48 UTC  CROP  P19 P19_c01.jpg scan_box=1170,1211,1599,1314 size=700x168
2026-12-02 09:44:48 UTC  CROP  P21 P21_c01.jpg scan_box=1482,1313,1578,1397 size=700x612
2026-12-02 09:44:48 UTC  CROP  P23 P23_c01.jpg scan_box=732,1419,1038,1520 size=700x231
2026-12-02 09:44:48 UTC  CROP  P25 P25_c01.jpg scan_box=260,1534,558,1635 size=700x237
2026-12-02 09:44:48 UTC  CROP  P28 P28_c01.jpg scan_box=4,3,116,100 size=700x606
2026-12-02 09:45:37 UTC  READINGS  places=10 letters=20 seen_sha256=2d31c4c9e1a06f9addf468a73bd0968b77c8bc9b3373823d68f132fafa3242f5
2026-12-02 09:46:49 UTC  CROP  X01 X01_c01.jpg scan_box=875,153,1243,237 size=700x160 on=G01
2026-12-02 09:46:49 UTC  CROP  X02 X02_c01.jpg scan_box=796,593,1110,690 size=700x216 on=G01
2026-12-02 09:47:54 UTC  APPLY  places=10 changed=6 page_sha256=3ce7652e8122c1f971c177fc84156459f3c4d7dce5e299e70a2a237d4ed746ac answers_sha256=9f3434e59db77ec927db0bb8445537029b36c08f526ea139f647ef962c0182b1 unknown_commands=0
2026-12-02 09:47:54 UTC  DONE  all conditions hold
2026-12-02 09:51:25 UTC  DONE  all conditions hold
```
