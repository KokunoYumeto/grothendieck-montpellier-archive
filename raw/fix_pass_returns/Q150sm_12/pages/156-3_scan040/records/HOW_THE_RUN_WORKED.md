# How the run worked: Q150sm_12_156-3_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150sm_12_156-3_040

Page: cote 156-3, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:20 UTC.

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
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:13 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-02 15:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=970,289,1194,382 size=700x291
2026-12-02 15:46:49 UTC  CROP  P04 P04_c01.jpg scan_box=728,514,907,626 size=700x438
2026-12-02 15:46:49 UTC  CROP  P07 P07_c01.jpg scan_box=749,857,1133,921 size=700x117
2026-12-02 15:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=690,968,1301,1110 size=700x163
2026-12-02 15:46:50 UTC  CROP  P10 P10_c01.jpg scan_box=1000,1305,1194,1388 size=700x299
2026-12-02 15:46:51 UTC  CROP  P10 P10_c02.jpg scan_box=319,1332,658,1431 size=700x204
2026-12-02 15:46:51 UTC  CROP  P11 P11_c01.jpg scan_box=923,1754,1201,1816 size=700x156
2026-12-02 15:46:52 UTC  CROP  P12 P12_c01.jpg scan_box=1291,1738,1392,1803 size=700x450
2026-12-02 15:46:52 UTC  CROP  P13 P13_c01.jpg scan_box=592,1810,994,1944 size=700x233
2026-12-02 15:46:53 UTC  CROP  P14 P14_c01.jpg scan_box=1015,1836,1092,1932 size=561x700
2026-12-02 15:47:22 UTC  CROP  P10 P10_c03.jpg scan_box=682,1324,973,1408 size=700x202
2026-12-02 15:47:59 UTC  READINGS  places=9 letters=14 seen_sha256=ebea1db296046b82364ae80b6a6145af209d8ef66ce9f32fef3b69535bdaba24
2026-12-02 15:49:20 UTC  APPLY  places=9 changed=3 page_sha256=c4d6d122e97df91b756c63b8e79470f869bb90a6772ce05a4acdc75cb9d41ef8 answers_sha256=157ebe9e674be965b9bf0c462129d85908e2e33383c14fa70375af423d31451d unknown_commands=0
2026-12-02 15:49:20 UTC  DONE  all conditions hold
```
