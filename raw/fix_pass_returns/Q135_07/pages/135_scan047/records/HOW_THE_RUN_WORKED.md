# How the run worked: Q135_07_135_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_07_135_047

Page: cote 135, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:03 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=9
2026-12-02 12:07:09 UTC  CROP  P08 P08_c01.jpg scan_box=431,1741,664,1847 size=700x318
2026-12-02 12:07:09 UTC  CROP  P08 P08_c02.jpg scan_box=707,2006,908,2101 size=700x331
2026-12-02 12:07:09 UTC  CROP  P10 P10_c01.jpg scan_box=25,2447,147,2574 size=672x700 on=page.jpg
2026-12-02 12:07:09 UTC  CROP  P10 P10_c02.jpg scan_box=1545,2439,1684,2582 size=680x700 on=page.jpg
2026-12-02 12:07:59 UTC  READINGS  places=2 letters=3 seen_sha256=477863dab80556dbccbb487e1201640315a3ef06a938928621217a62652b5039
2026-12-02 12:08:48 UTC  CROP  P10 P10_c03.jpg scan_box=1587,37,1679,164 size=507x700 on=page.jpg
2026-12-02 12:10:10 UTC  CROP  X01 X01_c01.jpg scan_box=491,2224,745,2288 size=700x176 on=G05
2026-12-02 12:11:41 UTC  APPLY  places=2 changed=1 page_sha256=578f5361f30d28bc52ebad3a78a96e97f59c83e01e1cd4a612df675fe3d6f468 answers_sha256=2bc126f907aa5e0f0ee8b154375ff981ed8bcf42bd1728fd5e942a7344e7e8fc unknown_commands=0
2026-12-02 12:11:42 UTC  DONE  all conditions hold
2026-12-02 12:15:20 UTC  DONE  all conditions hold
```
