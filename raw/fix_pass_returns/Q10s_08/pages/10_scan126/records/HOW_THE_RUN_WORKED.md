# How the run worked: Q10s_08_10_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_08_10_126

Page: cote 10, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:28 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=27
2026-12-02 15:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=618,165,719,231 size=700x457
2026-12-02 15:58:28 UTC  CROP  P03 P03_c01.jpg scan_box=1234,235,1346,303 size=700x425
2026-12-02 15:58:28 UTC  CROP  P04 P04_c01.jpg scan_box=1601,237,1685,301 size=700x533
2026-12-02 15:58:28 UTC  CROP  P13 P13_c01.jpg scan_box=339,945,753,1149 size=700x345
2026-12-02 15:58:29 UTC  CROP  P23 P23_c01.jpg scan_box=576,1547,736,1598 size=700x223
2026-12-02 15:58:29 UTC  CROP  P26 P26_c01.jpg scan_box=514,2000,1064,2083 size=700x106
2026-12-02 15:58:29 UTC  CROP  P26 P26_c02.jpg scan_box=1061,1996,1563,2072 size=700x106
2026-12-02 15:58:29 UTC  CROP  P27 P27_c01.jpg scan_box=466,2068,551,2113 size=700x371
2026-12-02 15:58:29 UTC  CROP  P28 P28_c01.jpg scan_box=1040,759,1608,814 size=700x68 on=G03
2026-12-02 15:58:30 UTC  CROP  P24 P24_c01.jpg scan_box=1200,1705,1477,1774 size=700x174 on=G06
2026-12-02 15:59:24 UTC  CROP  P27 P27_c02.jpg scan_box=529,2069,1092,2119 size=700x62
2026-12-02 16:00:01 UTC  READINGS  places=8 letters=9 seen_sha256=16d5fadf92c83d90b7e11ea4e2b54275967f214cb89c29d3578277af75b24978
2026-12-02 16:01:53 UTC  APPLY  places=8 changed=5 page_sha256=f13aaab22da1508515e11ccca1cddc59567b10f7e1576b7787343deaeacd95a9 answers_sha256=7e4e7c3fbb77ab3831161663ed47b6a6110a0ef960138bea1cc3f162b053a183 unknown_commands=4
2026-12-02 16:01:53 UTC  DONE  all conditions hold
2026-12-02 16:03:11 UTC  APPLY  places=8 changed=5 page_sha256=b27af05b7a73f6ab6bf19b6d2e8af32183628665c22c1a4f036da8bb78f96d69 answers_sha256=46b57929d2f392175e0729c419bd15cde8cb49b4d6d493e0d787e80451677b7f unknown_commands=0
2026-12-02 16:03:12 UTC  DONE  all conditions hold
```
