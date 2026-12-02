# How the run worked: Q16_14_16_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16_14_16_055

Page: cote 16, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SENSE | 4 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:11 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=15
2026-12-02 12:34:10 UTC  CROP  P01 P01_c01.jpg scan_box=249,45,482,157 size=700x336
2026-12-02 12:34:10 UTC  CROP  P01 P01_c02.jpg scan_box=483,36,720,158 size=700x360
2026-12-02 12:34:10 UTC  CROP  P02 P02_c01.jpg scan_box=723,157,811,231 size=700x589
2026-12-02 12:34:10 UTC  CROP  P03 P03_c01.jpg scan_box=1043,145,1256,258 size=700x371
2026-12-02 12:34:11 UTC  CROP  P04 P04_c01.jpg scan_box=1325,189,1499,246 size=700x229
2026-12-02 12:34:11 UTC  CROP  P05 P05_c01.jpg scan_box=268,276,456,410 size=700x499
2026-12-02 12:34:11 UTC  CROP  P08 P08_c01.jpg scan_box=1239,286,1336,348 size=700x447
2026-12-02 12:34:11 UTC  CROP  P09 P09_c01.jpg scan_box=702,433,853,493 size=700x278
2026-12-02 12:34:11 UTC  CROP  P10 P10_c01.jpg scan_box=1348,373,1508,499 size=700x551
2026-12-02 12:34:11 UTC  CROP  P12 P12_c01.jpg scan_box=470,539,557,595 size=700x451
2026-12-02 12:34:11 UTC  CROP  P13 P13_c01.jpg scan_box=1352,492,1605,558 size=700x183
2026-12-02 12:34:12 UTC  CROP  P14 P14_c01.jpg scan_box=982,607,1148,736 size=700x544
2026-12-02 12:34:12 UTC  CROP  P15 P15_c01.jpg scan_box=287,772,425,857 size=700x431
2026-12-02 12:38:34 UTC  READINGS  places=12 letters=24 seen_sha256=47f7340d8e6307b2cf3d1f7b6e4ad68355ad454c7f80b98cb9d531acbccba471
2026-12-02 12:44:04 UTC  CROP  X01 X01_c01.jpg scan_box=1366,507,1448,554 size=700x401 on=G01
2026-12-02 12:49:09 UTC  APPLY  places=12 changed=5 page_sha256=ab885035e87c7358b7962ca4771a81078c487455d9db10e49995e05605d0d586 answers_sha256=b1def943e250bc9c6ff03813af18fe77d8ef0778e322fe1cf72bfb9ce897d3e9 unknown_commands=0
2026-12-02 12:49:10 UTC  DONE  all conditions hold
2026-12-02 12:51:52 UTC  DONE  all conditions hold
```
