# How the run worked: Q12s_02_12_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_02_12_027

Page: cote 12, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:23 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-02 15:45:14 UTC  CROP  P04 P04_c01.jpg scan_box=280,847,710,1000 size=700x249
2026-12-02 15:45:14 UTC  CROP  P07 P07_c01.jpg scan_box=1357,1373,1568,1448 size=700x249
2026-12-02 15:45:14 UTC  CROP  P09 P09_c01.jpg scan_box=938,1480,1282,1577 size=700x197
2026-12-02 15:45:14 UTC  CROP  P10 P10_c01.jpg scan_box=492,1747,841,1872 size=700x251
2026-12-02 15:45:14 UTC  CROP  P11 P11_c01.jpg scan_box=864,1855,1062,1945 size=700x318
2026-12-02 15:45:15 UTC  CROP  P12 P12_c01.jpg scan_box=289,1958,470,2028 size=700x271
2026-12-02 15:45:15 UTC  CROP  P13 P13_c01.jpg scan_box=535,2023,858,2123 size=700x217
2026-12-02 15:46:06 UTC  CROP  P10 P10_c02.jpg scan_box=955,1747,1200,1849 size=700x291
2026-12-02 15:46:06 UTC  CROP  P13 P13_c02.jpg scan_box=920,2021,1208,2123 size=700x248
2026-12-02 15:46:06 UTC  CROP  P15 P15_c01.jpg scan_box=49,1961,229,2114 size=700x595
2026-12-02 15:46:50 UTC  READINGS  places=8 letters=9 seen_sha256=ecb831c2f56b03dbf3d0a24940af6887762f4af2db061c436068e23d9cbf09b7
2026-12-02 15:50:02 UTC  APPLY  places=8 changed=7 page_sha256=bf0c5197a7931412e98c3d0fb640994cd5437b9283f3a5f15e18c79dcb60f8ac answers_sha256=08be366c68dc943fa26f799d44339d351cbb4b09c6bdde50e3bbb168362dc9e8 unknown_commands=0
2026-12-02 15:50:02 UTC  DONE  all conditions hold
```
