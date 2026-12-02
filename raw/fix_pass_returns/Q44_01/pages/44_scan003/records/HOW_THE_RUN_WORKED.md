# How the run worked: Q44_01_44_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_01_44_003

Page: cote 44, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:53 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=3
2026-12-02 12:37:35 UTC  CROP  P01 P01_c01.jpg scan_box=469,191,738,376 size=700x481
2026-12-02 12:37:36 UTC  CROP  P01 P01_c02.jpg scan_box=479,754,1020,855 size=700x131
2026-12-02 12:37:36 UTC  CROP  P02 P02_c01.jpg scan_box=793,1541,1332,1660 size=700x155 on=G01
2026-12-02 12:37:36 UTC  CROP  P03 P03_c01.jpg scan_box=1308,1919,1457,2020 size=700x474
2026-12-02 12:37:36 UTC  CROP  P03 P03_c02.jpg scan_box=1118,1983,1361,2080 size=700x279
2026-12-02 12:38:24 UTC  READINGS  places=5 letters=8 seen_sha256=5a57da8eb9c36b87e509ccef8a38cb0141de76dd7cc6e663c6bcfefe0ea02b8c
2026-12-02 12:39:01 UTC  CROP  P03 P03_c03.jpg scan_box=596,2021,716,2074 size=700x309
2026-12-02 12:39:01 UTC  CROP  P04 P04_c01.jpg scan_box=1297,1274,1540,1393 size=700x343 on=G01
2026-12-02 12:39:02 UTC  CROP  P05 P05_c01.jpg scan_box=1230,2057,1444,2137 size=700x262 on=G02
2026-12-02 12:41:28 UTC  APPLY  places=5 changed=4 page_sha256=8bb666e1e431b1e96b83e61053d8ba5810ff34a4d374fafb2a4a6f4f5ac5c3b0 answers_sha256=3ebb0a2cab1c525b7f885fa23ff2d2e6ab48547eb70409c5eebb455c0f785cf2 unknown_commands=0
2026-12-02 12:41:28 UTC  DONE  all conditions hold
2026-12-02 13:04:47 UTC  DONE  all conditions hold
```
