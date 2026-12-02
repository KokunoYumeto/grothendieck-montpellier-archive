# How the run worked: Q134x2_24_134-2_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_24_134-2_102

Page: cote 134-2, scan 102. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:33 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=53
2026-12-02 09:05:28 UTC  CROP  P02 P02_c01.jpg scan_box=677,193,950,246 size=700x136
2026-12-02 09:05:28 UTC  CROP  P10 P10_c01.jpg scan_box=502,519,683,576 size=700x220
2026-12-02 09:05:29 UTC  CROP  P16 P16_c01.jpg scan_box=310,723,391,787 size=700x553
2026-12-02 09:05:29 UTC  CROP  P17 P17_c01.jpg scan_box=1245,724,1328,775 size=700x430
2026-12-02 09:05:29 UTC  CROP  P25 P25_c01.jpg scan_box=324,1102,384,1156 size=700x630
2026-12-02 09:05:29 UTC  CROP  P43 P43_c01.jpg scan_box=1423,1875,1545,1927 size=700x298
2026-12-02 09:05:29 UTC  CROP  P44 P44_c01.jpg scan_box=377,1982,447,2040 size=700x580
2026-12-02 09:05:29 UTC  CROP  P46 P46_c01.jpg scan_box=540,1980,610,2038 size=700x580
2026-12-02 09:05:30 UTC  CROP  P47 P47_c01.jpg scan_box=1102,1978,1194,2037 size=700x449
2026-12-02 09:05:30 UTC  CROP  P48 P48_c01.jpg scan_box=193,2089,257,2151 size=700x678
2026-12-02 09:05:30 UTC  CROP  P50 P50_c01.jpg scan_box=1195,2080,1252,2143 size=633x700
2026-12-02 09:05:30 UTC  CROP  P54 P54_c01.jpg scan_box=16,1988,396,2368 size=700x700 on=page.jpg
2026-12-02 09:06:50 UTC  READINGS  places=12 letters=12 seen_sha256=28be8b6434a1a840dc33e94aaa2141448ca06bad8f22cd4afda4c34bd6895bf5
2026-12-02 09:08:01 UTC  CROP  X01 X01_c01.jpg scan_box=1557,1967,1645,2041 size=700x589 on=G06
2026-12-02 09:09:21 UTC  APPLY  places=12 changed=11 page_sha256=f785baf52761d6618fc8a5dbd4adc416f3138309b79062777c97c58d2c38a880 answers_sha256=7c0794ef74e277a5f385a24897f5ffc2097b056d1a11c48f285a2ee7ba78649b unknown_commands=0
2026-12-02 09:09:21 UTC  DONE  all conditions hold
2026-12-02 09:40:49 UTC  DONE  all conditions hold
```
