# How the run worked: Q85_17_85_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_17_85_094

Page: cote 85, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:45 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=7
2026-12-02 12:42:35 UTC  CROP  P01 P01_c01.jpg scan_box=632,65,881,215 size=700x422
2026-12-02 12:42:35 UTC  CROP  P06 P06_c01.jpg scan_box=811,302,1006,670 size=371x700
2026-12-02 12:42:35 UTC  CROP  P06 P06_c02.jpg scan_box=345,779,589,986 size=700x594
2026-12-02 12:42:36 UTC  CROP  P07 P07_c01.jpg scan_box=963,915,1104,1028 size=700x561
2026-12-02 12:42:36 UTC  CROP  P08 P08_c01.jpg scan_box=1261,960,1598,1071 size=700x231
2026-12-02 12:42:36 UTC  CROP  P09 P09_c01.jpg scan_box=817,1230,1235,1350 size=700x201
2026-12-02 12:42:36 UTC  CROP  P09 P09_c02.jpg scan_box=870,1361,1403,1688 size=700x429
2026-12-02 12:42:36 UTC  CROP  P10 P10_c01.jpg scan_box=1118,1815,1648,2018 size=700x268
2026-12-02 12:42:37 UTC  CROP  P10 P10_c02.jpg scan_box=357,1746,694,2007 size=700x542
2026-12-02 12:42:37 UTC  CROP  P11 P11_c01.jpg scan_box=332,2099,879,2185 size=700x110
2026-12-02 12:42:37 UTC  CROP  P11 P11_c02.jpg scan_box=304,2192,810,2275 size=700x115
2026-12-02 12:43:41 UTC  READINGS  places=10 letters=20 seen_sha256=608d0dfbdc3e0af343cbc9d16700ceb2649570a57faeaf8a897e25add241134e
2026-12-02 12:44:40 UTC  CROP  P09 P09_c03.jpg scan_box=326,1105,436,1180 size=700x477
2026-12-02 12:47:43 UTC  APPLY  places=10 changed=7 page_sha256=dcb34cae9da54f579149501836d7b38ba58ee60a52672e6f8a6e34e1aacdbc2e answers_sha256=73540131b6bd6a7858d83defe1ef4b598b2d23144bcdd99e711303fef06bb14e unknown_commands=0
2026-12-02 12:47:43 UTC  DONE  all conditions hold
2026-12-02 13:07:17 UTC  APPLY  places=10 changed=7 page_sha256=63eb59fd78a659e32fdcc4ff8df704d0ac51ed1f27f3224330fde66b1d9972f8 answers_sha256=4503e9cf2454131415e8abfd495441189dd0668ab25dcc9eb155201f7d8ce898 unknown_commands=0
2026-12-02 13:07:17 UTC  DONE  all conditions hold
2026-12-02 13:11:22 UTC  APPLY  places=10 changed=7 page_sha256=63eb59fd78a659e32fdcc4ff8df704d0ac51ed1f27f3224330fde66b1d9972f8 answers_sha256=c8aec0dbdf18baed225d12420dddadbe47cd44ad02e9aca3082d3590779b0260 unknown_commands=0
2026-12-02 13:11:22 UTC  DONE  all conditions hold
2026-12-02 13:14:54 UTC  DONE  all conditions hold
```
