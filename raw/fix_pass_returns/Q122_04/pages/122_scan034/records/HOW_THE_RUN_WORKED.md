# How the run worked: Q122_04_122_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_04_122_034

Page: cote 122, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:49 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=4
2026-12-02 12:42:45 UTC  CROP  P01 P01_c01.jpg scan_box=205,131,255,206 size=467x700
2026-12-02 12:42:45 UTC  CROP  P02 P02_c01.jpg scan_box=208,211,513,280 size=700x158
2026-12-02 12:42:45 UTC  CROP  P02 P02_c02.jpg scan_box=827,210,1223,312 size=700x180
2026-12-02 12:42:45 UTC  CROP  P02 P02_c03.jpg scan_box=310,391,684,493 size=700x191
2026-12-02 12:42:46 UTC  CROP  P03 P03_c01.jpg scan_box=144,566,473,660 size=700x200
2026-12-02 12:42:46 UTC  CROP  P03 P03_c02.jpg scan_box=1234,558,1384,632 size=700x345
2026-12-02 12:42:46 UTC  CROP  P04 P04_c01.jpg scan_box=542,975,805,1028 size=700x141
2026-12-02 12:42:46 UTC  CROP  P04 P04_c02.jpg scan_box=679,869,1049,942 size=700x138
2026-12-02 12:42:47 UTC  CROP  P05 P05_c01.jpg scan_box=1379,358,1643,491 size=700x353
2026-12-02 12:42:47 UTC  CROP  P07 P07_c01.jpg scan_box=1074,799,1387,922 size=700x275
2026-12-02 12:50:50 UTC  READINGS  places=7 letters=11 seen_sha256=5df93a3514260c187bcceca42e8b58e7b2b62a649109dc1c4740956cf6b3dd22
2026-12-02 12:51:54 UTC  CROP  P03 P03_c03.jpg scan_box=1016,705,1145,755 size=700x271
2026-12-02 12:54:19 UTC  APPLY  places=7 changed=4 page_sha256=832bd1cc40fba5c51fbef7d5fc60c55b546d671254c11522698968874a8c7be4 answers_sha256=bd6b129564f268c0e2cdaf7afc7b20e8003876efedfede4f26a30a3db89a0ad1 unknown_commands=0
2026-12-02 12:54:19 UTC  DONE  all conditions hold
2026-12-02 13:08:14 UTC  DONE  all conditions hold
```
