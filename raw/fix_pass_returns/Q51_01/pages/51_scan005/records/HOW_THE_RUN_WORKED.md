# How the run worked: Q51_01_51_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_01_51_005

Page: cote 51, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 11:56:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:37 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=28
2026-12-02 11:34:34 UTC  CROP  P01 P01_c01.jpg scan_box=575,75,861,180 size=700x257
2026-12-02 11:34:34 UTC  CROP  P03 P03_c01.jpg scan_box=311,204,364,263 size=629x700
2026-12-02 11:34:34 UTC  CROP  P04 P04_c01.jpg scan_box=356,203,414,255 size=700x628
2026-12-02 11:34:35 UTC  CROP  P05 P05_c01.jpg scan_box=557,198,639,254 size=700x478
2026-12-02 11:34:35 UTC  CROP  P06 P06_c01.jpg scan_box=633,151,783,245 size=700x439
2026-12-02 11:34:35 UTC  CROP  P07 P07_c01.jpg scan_box=259,268,585,386 size=700x253
2026-12-02 11:34:35 UTC  CROP  P11 P11_c01.jpg scan_box=1012,476,1218,568 size=700x313
2026-12-02 11:34:35 UTC  CROP  P12 P12_c01.jpg scan_box=812,547,1229,635 size=700x148
2026-12-02 11:34:35 UTC  CROP  P15 P15_c01.jpg scan_box=316,669,553,748 size=700x233
2026-12-02 11:34:36 UTC  CROP  P17 P17_c01.jpg scan_box=1381,679,1546,755 size=700x322
2026-12-02 11:34:36 UTC  CROP  P19 P19_c01.jpg scan_box=555,977,724,1060 size=700x344
2026-12-02 11:34:36 UTC  CROP  P20 P20_c01.jpg scan_box=315,1214,1019,1337 size=700x122
2026-12-02 11:34:36 UTC  CROP  P21 P21_c01.jpg scan_box=1138,1250,1501,1333 size=700x160
2026-12-02 11:34:36 UTC  CROP  P21 P21_c02.jpg scan_box=348,1319,540,1415 size=700x350
2026-12-02 11:34:37 UTC  CROP  P22 P22_c01.jpg scan_box=1122,1326,1206,1413 size=676x700
2026-12-02 11:34:37 UTC  CROP  P27 P27_c01.jpg scan_box=629,1755,1012,1832 size=700x141
2026-12-02 11:35:57 UTC  READINGS  places=15 letters=29 seen_sha256=dd2e28a88e2d10bef571c5fc418cc8ea298609d93ee8ac038466bf864f21722d
2026-12-02 11:37:08 UTC  CROP  P17 P17_c02.jpg scan_box=1480,685,1546,753 size=679x700
2026-12-02 11:38:16 UTC  APPLY  places=15 changed=6 page_sha256=8b3aa0e78c50d633860a9468817ddf6d7ecac0ff72ebe0e5c7c78710575e64e6 answers_sha256=6bb7952a668b4acbcdf874e703efe20cef57ade74ce303af0caecb0489758c4f unknown_commands=0
2026-12-02 11:38:16 UTC  DONE  all conditions hold
2026-12-02 11:56:22 UTC  DONE  all conditions hold
```
