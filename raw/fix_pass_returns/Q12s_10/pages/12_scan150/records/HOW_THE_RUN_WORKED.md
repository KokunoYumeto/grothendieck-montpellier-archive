# How the run worked: Q12s_10_12_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_10_12_150

Page: cote 12, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 2 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |

| confidence | places |
|---|---|
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:01 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=13
2026-12-02 16:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=652,697,777,795 size=700x549
2026-12-02 16:26:10 UTC  CROP  P03 P03_c01.jpg scan_box=1110,859,1303,934 size=700x272
2026-12-02 16:26:10 UTC  CROP  X01 X01_c01.jpg scan_box=652,996,1503,1128 size=700x109 on=G02
2026-12-02 16:26:10 UTC  CROP  X02 X02_c01.jpg scan_box=607,227,735,280 size=700x290 on=G01
2026-12-02 16:26:25 UTC  READINGS  places=2 letters=2 seen_sha256=8794c817aece4d8031ca0d66cd00f3c6f595fc00cb37d722f12803659b7b84ab
2026-12-02 16:26:34 UTC  CROP-REFUSED  X01 used=4 cap=4
2026-12-02 16:26:34 UTC  CROP-REFUSED  X02 used=4 cap=4
2026-12-02 16:26:35 UTC  CROP  X03 X03_c01.jpg scan_box=1106,997,1255,1073 size=700x357 on=G02
2026-12-02 16:28:00 UTC  CROP  X04 X04_c01.jpg scan_box=1284,573,1399,643 size=700x426 on=G02
2026-12-02 16:28:00 UTC  CROP  X05 X05_c01.jpg scan_box=1001,1473,1097,1548 size=700x547 on=G03
2026-12-02 16:29:16 UTC  APPLY  places=2 changed=2 page_sha256=9f530bcb8826a19dd0cbe1dd61d24d1cddba5c1cca88df0038d727e8ce1b5c4f answers_sha256=dc031d66757179a64b89fbbecd7b9ff02ee38285060c2ec7c185caf9e0127fe3 unknown_commands=0
2026-12-02 16:29:16 UTC  DONE  all conditions hold
2026-12-02 16:30:08 UTC  DONE  all conditions hold
```
