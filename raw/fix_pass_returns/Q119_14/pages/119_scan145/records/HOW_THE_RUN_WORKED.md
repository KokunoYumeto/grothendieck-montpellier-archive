# How the run worked: Q119_14_119_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_14_119_145

Page: cote 119, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:33 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=12
2026-12-02 19:32:54 UTC  CROP  P01 P01_c01.jpg scan_box=975,66,1439,204 size=700x208
2026-12-02 19:32:54 UTC  CROP  P02 P02_c01.jpg scan_box=276,205,476,278 size=700x256
2026-12-02 19:32:55 UTC  CROP  P03 P03_c01.jpg scan_box=601,209,786,337 size=700x484
2026-12-02 19:32:55 UTC  CROP  P04 P04_c01.jpg scan_box=1001,179,1103,288 size=655x700
2026-12-02 19:32:56 UTC  CROP  P05 P05_c01.jpg scan_box=1474,524,1591,584 size=700x359
2026-12-02 19:32:57 UTC  CROP  P06 P06_c01.jpg scan_box=1150,580,1523,645 size=700x122
2026-12-02 19:32:58 UTC  CROP  P08 P08_c01.jpg scan_box=717,830,786,889 size=700x599
2026-12-02 19:32:59 UTC  CROP  P09 P09_c01.jpg scan_box=952,853,1258,921 size=700x156
2026-12-02 19:32:59 UTC  CROP  P10 P10_c01.jpg scan_box=280,953,540,1000 size=700x127
2026-12-02 19:33:00 UTC  CROP  P12 P12_c01.jpg scan_box=456,1016,532,1081 size=700x599
2026-12-02 19:33:01 UTC  CROP  P13 P13_c01.jpg scan_box=25,25,246,227 size=700x640 on=G01
2026-12-02 19:33:02 UTC  CROP  P14 P14_c01.jpg scan_box=1432,50,1675,288 size=700x686 on=G01
2026-12-02 19:33:02 UTC  CROP  P15 P15_c01.jpg scan_box=28,711,350,1035 size=696x700 on=G03
2026-12-02 19:34:26 UTC  READINGS  places=14 letters=27 seen_sha256=fe348d865ed2f7da281a547547879339ea444958f3704ea5bd0bb484c85183c8
2026-12-02 19:36:02 UTC  CROP  P15 P15_c02.jpg scan_box=0,685,344,1043 size=673x700 on=page.jpg
2026-12-02 19:36:02 UTC  CROP  P10 P10_c02.jpg scan_box=390,962,553,1009 size=700x202
2026-12-02 19:36:03 UTC  CROP  P12 P12_c02.jpg scan_box=529,1030,609,1068 size=700x332
2026-12-02 19:37:52 UTC  APPLY  places=14 changed=9 page_sha256=c3b5288fbc7cc11972985f64cc55837aa764b32c64003b21f9b02fd611a7ff03 answers_sha256=5fd0dcfe47b4ddfd6cbb322744b701a289067e8353a1b139f4b71754febdb323 unknown_commands=1
2026-12-02 19:37:52 UTC  DONE  all conditions hold
```
