# How the run worked: Q150sm_12_150_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150sm_12_150_083

Page: cote 150, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:04 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=13
2026-12-02 15:43:50 UTC  CROP  P01 P01_c01.jpg scan_box=921,231,1080,313 size=700x361
2026-12-02 15:43:50 UTC  CROP  P01 P01_c02.jpg scan_box=1237,142,1356,245 size=700x606
2026-12-02 15:43:51 UTC  CROP  P04 P04_c01.jpg scan_box=804,1055,971,1206 size=700x633
2026-12-02 15:43:51 UTC  CROP  P08 P08_c01.jpg scan_box=540,1690,912,1828 size=700x260
2026-12-02 15:43:52 UTC  CROP  P09 P09_c01.jpg scan_box=928,1813,1225,1923 size=700x259
2026-12-02 15:43:52 UTC  CROP  P10 P10_c01.jpg scan_box=832,1933,976,1990 size=700x277
2026-12-02 15:44:47 UTC  READINGS  places=6 letters=8 seen_sha256=a1b9c1f344ee121b4da3fc875a3804693a2ed0985550f6193549f05e5fcaedcb
2026-12-02 15:45:27 UTC  CROP  P01 P01_c03.jpg scan_box=1191,382,1367,439 size=700x227
2026-12-02 15:45:27 UTC  CROP  P04 P04_c02.jpg scan_box=1034,1123,1177,1206 size=700x406
2026-12-02 15:45:27 UTC  CROP  X01 X01_c01.jpg scan_box=1362,2069,1650,2163 size=700x228 on=G06
2026-12-02 15:46:13 UTC  APPLY  places=6 changed=4 page_sha256=322b294f939a10e1d040c84e46a5efec4e45ea0a14c3667a91841a3c7a44940d answers_sha256=ae4e46b0f1e6c59c9df3fb992dbee402265c96fdc37ce735d4235652785d6c47 unknown_commands=0
2026-12-02 15:46:13 UTC  DONE  all conditions hold
```
