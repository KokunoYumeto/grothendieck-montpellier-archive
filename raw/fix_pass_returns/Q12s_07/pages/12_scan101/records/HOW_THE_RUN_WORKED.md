# How the run worked: Q12s_07_12_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_07_12_101

Page: cote 12, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:48 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=6
2026-12-02 15:42:42 UTC  CROP  P04 P04_c01.jpg scan_box=188,299,547,478 size=700x349
2026-12-02 15:42:43 UTC  CROP  P06 P06_c01.jpg scan_box=221,731,497,814 size=700x211
2026-12-02 15:42:43 UTC  CROP  P06 P06_c02.jpg scan_box=480,727,825,1032 size=700x619
2026-12-02 15:42:44 UTC  CROP  P07 P07_c01.jpg scan_box=353,1148,731,1343 size=700x361
2026-12-02 15:42:44 UTC  CROP  P07 P07_c02.jpg scan_box=784,1122,1145,1274 size=700x295
2026-12-02 15:42:45 UTC  CROP  P08 P08_c01.jpg scan_box=15,1327,504,1441 size=700x163
2026-12-02 15:42:45 UTC  CROP  P10 P10_c01.jpg scan_box=1201,957,1643,1162 size=700x325 on=G04
2026-12-02 15:42:46 UTC  CROP  P10 P10_c02.jpg scan_box=1288,1140,1657,1506 size=700x694 on=G04
2026-12-02 15:43:31 UTC  CROP  P10 P10_c03.jpg scan_box=367,1526,458,1627 size=631x700 on=G04
2026-12-02 15:44:08 UTC  READINGS  places=5 letters=7 seen_sha256=02d21f1869dbc11a32df267e34098b81e384c4c9d9c4c7bff1bf0847c4a79bfc
2026-12-02 15:46:52 UTC  APPLY  places=5 changed=4 page_sha256=7a3f9f63461018b1e8ac2bf5e963c197ce45be05a3db0b796b03db3ac6cacb6c answers_sha256=817b2d31952d9997b8c45a8d7ca5234ea10c00ed253a216b1b42c107a6b11bfc unknown_commands=0
2026-12-02 15:46:52 UTC  DONE  all conditions hold
```
