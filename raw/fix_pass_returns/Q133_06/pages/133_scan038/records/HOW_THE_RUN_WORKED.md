# How the run worked: Q133_06_133_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_06_133_038

Page: cote 133, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:16 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-02 12:15:43 UTC  CROP  P02 P02_c01.jpg scan_box=729,181,828,268 size=700x615
2026-12-02 12:15:43 UTC  CROP  P03 P03_c01.jpg scan_box=331,296,424,375 size=700x595
2026-12-02 12:15:44 UTC  CROP  P03 P03_c02.jpg scan_box=422,297,588,405 size=700x455
2026-12-02 12:15:44 UTC  CROP  P04 P04_c01.jpg scan_box=252,552,643,640 size=700x158
2026-12-02 12:15:44 UTC  CROP  P05 P05_c01.jpg scan_box=330,668,500,730 size=700x255
2026-12-02 12:15:44 UTC  CROP  P05 P05_c02.jpg scan_box=633,747,1029,831 size=700x148 on=G03
2026-12-02 12:15:45 UTC  CROP  P05 P05_c03.jpg scan_box=190,767,596,850 size=700x143
2026-12-02 12:15:45 UTC  CROP  P06 P06_c01.jpg scan_box=298,1008,575,1106 size=700x248
2026-12-02 12:15:45 UTC  CROP  P06 P06_c02.jpg scan_box=961,1020,1194,1130 size=700x330
2026-12-02 12:15:45 UTC  CROP  P07 P07_c01.jpg scan_box=348,1086,758,1181 size=700x162
2026-12-02 12:17:07 UTC  READINGS  places=6 letters=12 seen_sha256=8f406f5b8946cd950d9e0f948de0f368f17e42d6b0fb2fab0cf3ae89b02ef811
2026-12-02 12:19:54 UTC  APPLY  places=6 changed=3 page_sha256=0cf8cb8106e03e08d6e075e687e56ec3117e5bcbbd14e8bda5928ce34993f29e answers_sha256=1d11cb1aa7384aa37b1afa5ba423d567334e579ae24f01547a9eef6abccc98a6 unknown_commands=0
2026-12-02 12:19:54 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```
