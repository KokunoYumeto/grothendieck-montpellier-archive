# How the run worked: Q142sm_10_147_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142sm_10_147_134

Page: cote 147, scan 134. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:06:17 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=13
2026-12-02 16:23:26 UTC  CROP  P01 P01_c01.jpg scan_box=1160,70,1442,156 size=700x213
2026-12-02 16:23:26 UTC  CROP  P05 P05_c01.jpg scan_box=336,1533,782,1652 size=700x187
2026-12-02 16:23:27 UTC  CROP  P07 P07_c01.jpg scan_box=1312,1632,1692,1873 size=700x444 on=page.jpg
2026-12-02 16:23:28 UTC  CROP  P08 P08_c01.jpg scan_box=1499,1717,1622,1810 size=700x529
2026-12-02 16:23:28 UTC  CROP  P09 P09_c01.jpg scan_box=565,1808,871,1953 size=700x332
2026-12-02 16:23:28 UTC  CROP  P09 P09_c02.jpg scan_box=994,1797,1277,1938 size=700x349
2026-12-02 16:23:29 UTC  CROP  P12 P12_c01.jpg scan_box=459,2067,823,2173 size=700x204
2026-12-02 16:23:29 UTC  CROP  P16 P16_c01.jpg scan_box=25,1646,463,2192 size=562x700
2026-12-02 16:23:30 UTC  CROP  X01 X01_c01.jpg scan_box=817,272,966,334 size=700x291 on=G02
2026-12-02 16:23:30 UTC  CROP  X02 X02_c01.jpg scan_box=628,452,1220,632 size=700x213 on=page.jpg
2026-12-02 16:24:00 UTC  READINGS  places=8 letters=9 seen_sha256=a2d3817178ed6047b56a02e17f6f288b05aaa916c461aa8bf182a82ccdc2f101
2026-12-02 16:25:03 UTC  APPLY  places=8 changed=3 page_sha256=7f0b341ee1a9b5dbd384f29be198f647b53aec67632bf5f214efb792450cd849 answers_sha256=46455d0ce01ebe2d809aa2fc047b03856422f65034309058cf7e22db15715fca unknown_commands=0
2026-12-02 16:25:04 UTC  DONE  all conditions hold
2026-12-02 16:31:26 UTC  DONE  all conditions hold
```
