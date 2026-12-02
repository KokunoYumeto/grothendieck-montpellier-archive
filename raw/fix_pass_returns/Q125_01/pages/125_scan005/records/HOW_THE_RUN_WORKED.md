# How the run worked: Q125_01_125_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_01_125_005

Page: cote 125, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:51 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=7
2026-12-02 11:51:26 UTC  CROP  P01 P01_c01.jpg scan_box=315,102,497,213 size=700x427
2026-12-02 11:51:26 UTC  CROP  P02 P02_c01.jpg scan_box=1080,258,1454,354 size=700x180
2026-12-02 11:51:26 UTC  CROP  P02 P02_c02.jpg scan_box=290,242,676,344 size=700x185
2026-12-02 11:51:26 UTC  CROP  P03 P03_c01.jpg scan_box=684,334,821,420 size=700x439
2026-12-02 11:51:26 UTC  CROP  P03 P03_c02.jpg scan_box=1267,335,1573,445 size=700x252 on=page.jpg
2026-12-02 11:51:27 UTC  CROP  P04 P04_c01.jpg scan_box=1053,452,1358,553 size=700x232
2026-12-02 11:51:27 UTC  CROP  P04 P04_c02.jpg scan_box=902,571,1273,711 size=700x264
2026-12-02 11:51:27 UTC  CROP  P05 P05_c01.jpg scan_box=548,789,855,858 size=700x157
2026-12-02 11:51:27 UTC  CROP  P05 P05_c02.jpg scan_box=1097,797,1279,891 size=700x362
2026-12-02 11:51:27 UTC  CROP  P06 P06_c01.jpg scan_box=312,887,635,1025 size=700x299
2026-12-02 11:51:27 UTC  CROP  P06 P06_c02.jpg scan_box=1108,911,1428,996 size=700x186
2026-12-02 11:51:27 UTC  CROP  P06 P06_c03.jpg scan_box=632,913,1092,999 size=700x131
2026-12-02 11:52:46 UTC  CROP  P05 P05_c03.jpg scan_box=1219,808,1272,858 size=700x660
2026-12-02 11:53:06 UTC  READINGS  places=6 letters=12 seen_sha256=265253f6925e236de4614382551635e9d953676c39e6b53e7a74687006526f51
2026-12-02 11:55:00 UTC  APPLY  places=6 changed=3 page_sha256=f19d6798d238b5a87e25aec804c3421c5ab94cad6e792e987009cc239a5da847 answers_sha256=ae4fae688e01a6257c79e83ada40f2e31d3a4883957693bb5b8cb15f41a8ae64 unknown_commands=0
2026-12-02 11:55:01 UTC  DONE  all conditions hold
2026-12-02 12:17:40 UTC  DONE  all conditions hold
```
