# How the run worked: Q142s_02_142_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_02_142_016

Page: cote 142, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 16:37:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:28:25 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-02 16:29:11 UTC  CROP  P01 P01_c01.jpg scan_box=398,163,787,253 size=700x162
2026-12-02 16:29:11 UTC  CROP  X01 X01_c01.jpg scan_box=1383,157,1633,244 size=700x244 on=G01
2026-12-02 16:29:11 UTC  CROP  P04 P04_c01.jpg scan_box=407,389,910,484 size=700x132
2026-12-02 16:29:11 UTC  CROP  P05 P05_c01.jpg scan_box=360,628,510,715 size=700x406
2026-12-02 16:29:11 UTC  CROP  X02 X02_c01.jpg scan_box=716,933,970,1030 size=700x267 on=G02
2026-12-02 16:29:12 UTC  CROP  P08 P08_c01.jpg scan_box=368,1227,536,1317 size=700x375
2026-12-02 16:29:12 UTC  CROP  P09 P09_c01.jpg scan_box=222,1711,702,1837 size=700x184
2026-12-02 16:29:12 UTC  CROP  P10 P10_c01.jpg scan_box=391,1938,498,2019 size=700x530
2026-12-02 16:29:12 UTC  CROP  P11 P11_c01.jpg scan_box=1374,2118,1641,2198 size=700x210
2026-12-02 16:29:12 UTC  CROP  P13 P13_c01.jpg scan_box=3,171,470,509 size=700x507 on=page.jpg
2026-12-02 16:29:12 UTC  CROP  P13 P13_c02.jpg scan_box=3,358,402,768 size=681x700 on=page.jpg
2026-12-02 16:29:51 UTC  CROP  X03 X03_c01.jpg scan_box=747,457,1633,587 size=700x103 on=G01
2026-12-02 16:30:46 UTC  READINGS  places=9 letters=10 seen_sha256=cc6001aa12e350976fedb9110d0d0db098d79b75bcd519f477c1c2391a69a8c2
2026-12-02 16:35:07 UTC  APPLY  places=9 changed=9 page_sha256=b325a8606777eb3b1d16a50425d486b4576be0a400217b2e2245c3d5691e8c68 answers_sha256=16028827e973ee892c3cdad7021c59f0f9d8c8ec78941b9cd71720520e272586 unknown_commands=0
2026-12-02 16:35:08 UTC  DONE  all conditions hold
2026-12-02 16:37:17 UTC  DONE  all conditions hold
```
