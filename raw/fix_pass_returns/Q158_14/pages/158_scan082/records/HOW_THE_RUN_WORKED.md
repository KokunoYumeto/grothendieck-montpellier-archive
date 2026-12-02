# How the run worked: Q158_14_158_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_14_158_082

Page: cote 158, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:06 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 13:00:22 UTC  CROP  P01 P01_c01.jpg scan_box=197,46,247,172 size=278x700
2026-12-02 13:00:22 UTC  CROP  P02 P02_c01.jpg scan_box=306,80,573,370 size=644x700
2026-12-02 13:00:22 UTC  CROP  P04 P04_c01.jpg scan_box=1418,320,1546,399 size=700x432
2026-12-02 13:00:22 UTC  CROP  P05 P05_c01.jpg scan_box=686,425,1024,661 size=700x489
2026-12-02 13:00:23 UTC  CROP  P06 P06_c01.jpg scan_box=481,854,713,1039 size=700x558
2026-12-02 13:00:23 UTC  CROP  P08 P08_c01.jpg scan_box=561,1140,797,1273 size=700x394
2026-12-02 13:00:23 UTC  CROP  P09 P09_c01.jpg scan_box=222,1291,627,1427 size=700x235
2026-12-02 13:00:23 UTC  CROP  P10 P10_c01.jpg scan_box=915,1300,1174,1559 size=700x700
2026-12-02 13:00:24 UTC  CROP  P10 P10_c02.jpg scan_box=1209,1284,1544,1533 size=700x520
2026-12-02 13:00:24 UTC  CROP  P11 P11_c01.jpg scan_box=235,1594,319,1669 size=700x625
2026-12-02 13:00:24 UTC  CROP  P12 P12_c01.jpg scan_box=500,1571,585,1646 size=700x618
2026-12-02 13:00:25 UTC  CROP  P13 P13_c01.jpg scan_box=666,1576,882,1652 size=700x246
2026-12-02 13:00:25 UTC  CROP  P16 P16_c01.jpg scan_box=1305,1867,1588,1961 size=700x233
2026-12-02 13:00:25 UTC  CROP  P16 P16_c02.jpg scan_box=244,2045,475,2135 size=700x273
2026-12-02 13:00:25 UTC  CROP  P17 P17_c01.jpg scan_box=980,2001,1251,2094 size=700x240
2026-12-02 13:00:26 UTC  CROP  P18 P18_c01.jpg scan_box=692,2110,1163,2207 size=700x144
2026-12-02 13:00:26 UTC  CROP  P19 P19_c01.jpg scan_box=240,2250,356,2333 size=700x501
2026-12-02 13:02:16 UTC  CROP  P05 P05_c02.jpg scan_box=845,491,1033,609 size=700x439
2026-12-02 13:02:16 UTC  CROP  P06 P06_c02.jpg scan_box=516,946,685,1037 size=700x377
2026-12-02 13:02:17 UTC  CROP  P18 P18_c02.jpg scan_box=880,2146,953,2192 size=700x441
2026-12-02 13:03:32 UTC  READINGS  places=15 letters=29 seen_sha256=b990fa5945a9e897c0f67dd640216dc9b1edb60c4bbc56565cc635e6c87af537
2026-12-02 13:04:58 UTC  CROP  P18 P18_c03.jpg scan_box=238,2161,330,2228 size=700x510
2026-12-02 13:06:36 UTC  APPLY  places=15 changed=7 page_sha256=515a378fc53b0e61e9280b4096cb0b32feee4a49f7a586ff6243d873e5cd996f answers_sha256=a05ef03087fb01b39b9ba53cf2ec4289284eb0958681628d937aa0de499b0c9a unknown_commands=0
2026-12-02 13:06:36 UTC  DONE  all conditions hold
2026-12-02 13:15:44 UTC  DONE  all conditions hold
```
