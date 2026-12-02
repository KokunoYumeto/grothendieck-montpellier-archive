# How the run worked: Q23_05_23_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_05_23_045

Page: cote 23, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:23 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=24
2026-12-02 19:30:53 UTC  CROP  P01 P01_c01.jpg scan_box=1530,21,1662,92 size=700x377
2026-12-02 19:30:54 UTC  CROP  P12 P12_c01.jpg scan_box=1133,676,1275,758 size=700x404
2026-12-02 19:30:54 UTC  CROP  P14 P14_c01.jpg scan_box=1351,969,1519,1059 size=700x375
2026-12-02 19:30:55 UTC  CROP  P15 P15_c01.jpg scan_box=859,1127,1049,1208 size=700x298
2026-12-02 19:30:55 UTC  CROP  P16 P16_c01.jpg scan_box=1296,1242,1509,1325 size=700x273
2026-12-02 19:30:55 UTC  CROP  P21 P21_c01.jpg scan_box=683,1709,813,1796 size=700x468
2026-12-02 19:31:58 UTC  READINGS  places=6 letters=12 seen_sha256=c94c36d7981dbfb8f11d1166e67dc50f0fd12ad4b2064edbf6240351cdf155e5
2026-12-02 19:32:06 UTC  CROP  P16 P16_c02.jpg scan_box=1096,1253,1172,1327 size=700x682
2026-12-02 19:32:46 UTC  APPLY  places=6 changed=2 page_sha256=676eed2e534c3dc3a233022fb4cb6aa77c145467ddf008c4838e0a5167109d20 answers_sha256=7a2b2bb2bbd6b8199fbbeb06f830523cf6c1f4f8698f085f28308c99ba38556e unknown_commands=0
2026-12-02 19:32:47 UTC  DONE  all conditions hold
2026-12-02 19:37:49 UTC  DONE  all conditions hold
```
