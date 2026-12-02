# How the run worked: Q142s_11_142_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_11_142_083

Page: cote 142, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:30 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=6
2026-12-02 16:25:44 UTC  CROP  P04 P04_c01.jpg scan_box=653,1575,778,1671 size=700x538
2026-12-02 16:25:44 UTC  CROP  P04 P04_c02.jpg scan_box=855,1554,1205,1639 size=700x170
2026-12-02 16:25:44 UTC  CROP  P05 P05_c01.jpg scan_box=296,1967,584,2072 size=700x255
2026-12-02 16:25:44 UTC  CROP  P06 P06_c01.jpg scan_box=755,2029,1033,2125 size=700x242
2026-12-02 16:25:45 UTC  CROP  X01 X01_c01.jpg scan_box=268,1122,503,1228 size=700x316 on=G02
2026-12-02 16:25:45 UTC  CROP  X02 X02_c01.jpg scan_box=331,43,1651,255 size=700x112 on=page.jpg
2026-12-02 16:26:00 UTC  CROP  P06 P06_c02.jpg scan_box=945,2026,1034,2112 size=700x676
2026-12-02 16:26:21 UTC  READINGS  places=4 letters=6 seen_sha256=59c05787a7319b4ba1b1562560d2412db7630d26cdeacdb5a420a1469fe2448a
2026-12-02 16:27:38 UTC  APPLY  places=4 changed=2 page_sha256=9cf432f15cdfb8e47e9d9b165fd42089fc744ca0895aed0a0953a1bd5527f7c1 answers_sha256=03bd153e9de02a859406cd8f4b0f2cac6e1aab8839aa01776e3ca555e00c4f8e unknown_commands=0
2026-12-02 16:27:38 UTC  DONE  all conditions hold
2026-12-02 16:28:36 UTC  DONE  all conditions hold
```
