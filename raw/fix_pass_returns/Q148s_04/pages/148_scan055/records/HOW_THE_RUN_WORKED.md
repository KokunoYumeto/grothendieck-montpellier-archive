# How the run worked: Q148s_04_148_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_04_148_055

Page: cote 148, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:29 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=17
2026-12-02 15:59:25 UTC  CROP  P04 P04_c01.jpg scan_box=1388,615,1555,718 size=700x432
2026-12-02 15:59:25 UTC  CROP  P04 P04_c02.jpg scan_box=728,615,1421,715 size=700x101
2026-12-02 15:59:25 UTC  CROP  P05 P05_c01.jpg scan_box=1197,710,1434,791 size=700x239
2026-12-02 15:59:25 UTC  CROP  P07 P07_c01.jpg scan_box=356,1205,434,1285 size=682x700
2026-12-02 15:59:25 UTC  CROP  P08 P08_c01.jpg scan_box=1310,1277,1423,1331 size=700x335
2026-12-02 15:59:26 UTC  CROP  P09 P09_c01.jpg scan_box=485,1394,607,1456 size=700x356
2026-12-02 15:59:26 UTC  CROP  P11 P11_c01.jpg scan_box=271,1460,750,1593 size=700x194
2026-12-02 15:59:26 UTC  CROP  P12 P12_c01.jpg scan_box=284,1580,902,1658 size=700x88
2026-12-02 15:59:26 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1875,1435,1976 size=700x291
2026-12-02 15:59:26 UTC  CROP  P17 P17_c01.jpg scan_box=888,2091,1050,2183 size=700x398
2026-12-02 15:59:26 UTC  CROP  X01 X01_c01.jpg scan_box=1279,1665,1370,1713 size=700x369 on=G06
2026-12-02 16:00:19 UTC  READINGS  places=9 letters=10 seen_sha256=0c167c60d24d96e683721472f34cdb35d599f174d31275b3263e4e68c0d3bff8
2026-12-02 16:05:15 UTC  APPLY  places=9 changed=6 page_sha256=3c264fff946657b68aef7f9ff931bc3ade224296d44097940da3014135041fa4 answers_sha256=b418f479ae963d4d2ffb94480d16a8af32465ae00d8a44c1798b51eed28db067 unknown_commands=0
2026-12-02 16:05:15 UTC  DONE  all conditions hold
```
