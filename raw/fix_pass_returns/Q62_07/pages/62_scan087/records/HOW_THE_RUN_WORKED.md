# How the run worked: Q62_07_62_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_07_62_087

Page: cote 62, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:32:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 3 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:01 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=12
2026-12-02 13:12:49 UTC  CROP  P01 P01_c01.jpg scan_box=595,254,762,314 size=700x251
2026-12-02 13:12:49 UTC  CROP  P01 P01_c02.jpg scan_box=534,37,1237,161 size=700x123
2026-12-02 13:12:49 UTC  CROP  P01 P01_c03.jpg scan_box=787,148,1056,252 size=700x271
2026-12-02 13:12:49 UTC  CROP  P01 P01_c04.jpg scan_box=857,252,1489,335 size=700x92
2026-12-02 13:12:49 UTC  CROP  P02 P02_c01.jpg scan_box=1041,366,1129,429 size=700x501
2026-12-02 13:12:50 UTC  CROP  P03 P03_c01.jpg scan_box=1227,359,1334,423 size=700x419
2026-12-02 13:12:50 UTC  CROP  P04 P04_c01.jpg scan_box=717,434,820,556 size=591x700
2026-12-02 13:12:50 UTC  CROP  P04 P04_c02.jpg scan_box=948,427,1274,499 size=700x155
2026-12-02 13:12:50 UTC  CROP  P06 P06_c01.jpg scan_box=877,869,1127,941 size=700x202
2026-12-02 13:12:50 UTC  CROP  P07 P07_c01.jpg scan_box=969,974,1143,1047 size=700x294
2026-12-02 13:12:50 UTC  CROP  P07 P07_c02.jpg scan_box=1220,988,1495,1101 size=700x288
2026-12-02 13:12:51 UTC  CROP  P09 P09_c01.jpg scan_box=824,1423,1042,1494 size=700x228
2026-12-02 13:12:51 UTC  CROP  P10 P10_c01.jpg scan_box=862,1508,1245,1625 size=700x214
2026-12-02 13:12:51 UTC  CROP  P11 P11_c01.jpg scan_box=897,1648,1154,1792 size=700x392
2026-12-02 13:12:51 UTC  CROP  P12 P12_c01.jpg scan_box=795,1944,899,2055 size=656x700
2026-12-02 13:13:42 UTC  READINGS  places=10 letters=20 seen_sha256=ffa21a56c22ea956c964c5a0d917bbbf8715a717ae91cb2daed302a653f55722
2026-12-02 13:14:44 UTC  CROP-REFUSED  P01 used=15 cap=15
2026-12-02 13:14:45 UTC  CROP-REFUSED  P10 used=15 cap=15
2026-12-02 13:14:45 UTC  CROP-REFUSED  P12 used=15 cap=15
2026-12-02 13:16:15 UTC  APPLY  places=10 changed=7 page_sha256=6980118480a0512f2f4324bfb4843e37539eb4d3c2a08522919d0f0c8fa5cc65 answers_sha256=6ef7aaaea9fffa49ac95634ccbf6134120a776abb95da140bcfb85fd291f6f18 unknown_commands=0
2026-12-02 13:16:15 UTC  DONE  all conditions hold
2026-12-02 13:32:35 UTC  DONE  all conditions hold
```
