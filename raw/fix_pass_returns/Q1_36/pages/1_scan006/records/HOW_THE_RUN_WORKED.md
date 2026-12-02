# How the run worked: Q1_36_1_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_36_1_006

Page: cote 1, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:58 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=13
2026-12-02 09:21:47 UTC  CROP  P01 P01_c01.jpg scan_box=730,43,850,101 size=700x338
2026-12-02 09:21:47 UTC  CROP  P03 P03_c01.jpg scan_box=1231,111,1382,177 size=700x306
2026-12-02 09:21:48 UTC  CROP  P04 P04_c01.jpg scan_box=1505,207,1581,278 size=700x654
2026-12-02 09:21:48 UTC  CROP  P05 P05_c01.jpg scan_box=941,286,1069,350 size=700x350
2026-12-02 09:21:48 UTC  CROP  P07 P07_c01.jpg scan_box=1135,285,1637,386 size=700x141
2026-12-02 09:21:48 UTC  CROP  P10 P10_c01.jpg scan_box=311,679,420,757 size=700x501
2026-12-02 09:22:33 UTC  READINGS  places=7 letters=14 seen_sha256=1018cf5c58aab64c10c3820b460fbce4d0752cc36edc61c7770dc97390941be2
2026-12-02 09:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=229,103,561,182 size=700x167 on=G01
2026-12-02 09:23:33 UTC  CROP  X02 X02_c01.jpg scan_box=1382,111,1669,174 size=700x154 on=G01
2026-12-02 09:23:33 UTC  CROP  X03 X03_c01.jpg scan_box=785,193,900,252 size=700x359 on=G01
2026-12-02 09:24:46 UTC  APPLY  places=7 changed=2 page_sha256=4ccfcb64aafc714ae68250af65f827097e548b36fa079330f14f0f06ff344028 answers_sha256=62e992a9220140f79ba6b31ab1080728a6759f454f8cdf315ed60cfe606b81a7 unknown_commands=0
2026-12-02 09:24:46 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
