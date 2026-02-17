# Agentic response analysis (best/worst)

## BPR

### Best (n=50)

- Unique items: 14
- Repeated items (count>=2): 5
- Top repeated items:

| item_id | count | share |
| --- | --- | --- |
| 7101 | 21 | 42.00% |
| 14763 | 14 | 28.00% |
| 7950 | 2 | 4.00% |
| 4786 | 2 | 4.00% |
| 15747 | 2 | 4.00% |

### Worst (n=50)

- Unique items: 48
- Repeated items (count>=2): 2
- Top repeated items:

| item_id | count | share |
| --- | --- | --- |
| 8528 | 2 | 4.00% |
| 5642 | 2 | 4.00% |

### Item overlap

- Best items: 14
- Worst items: 48
- Overlap: 0

## VBPR

### Best (n=50)

- Unique items: 26
- Repeated items (count>=2): 10
- Top repeated items:

| item_id | count | share |
| --- | --- | --- |
| 14763 | 10 | 20.00% |
| 17571 | 5 | 10.00% |
| 9735 | 4 | 8.00% |
| 7101 | 3 | 6.00% |
| 9478 | 2 | 4.00% |

### Worst (n=50)

- Unique items: 50
- Repeated items (count>=2): 0
- Top repeated items: none

### Item overlap

- Best items: 26
- Worst items: 50
- Overlap: 0

## Agentic score vs recall@10

The agentic scores come from the JSONL responses. Recall@10 comes from the best/worst CSVs (best=1, worst=0).

| model | split | rows | recall@10 | mean_agentic | std_agentic | min_agentic | max_agentic | missing_agentic |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BPR | best | 50 | 1 | 0.763 | 0.251 | 0.15 | 0.95 | 0 |
| BPR | worst | 50 | 0 | 0.541 | 0.308 | 0.05 | 0.95 | 0 |
| VBPR | best | 50 | 1 | 0.744 | 0.228 | 0.50 | 0.95 | 0 |
| VBPR | worst | 50 | 0 | 0.586 | 0.279 | 0.00 | 0.95 | 0 |

### Point-biserial correlation (best+worst)

| model | rows | correlation (agentic_score vs recall@10) |
| --- | --- | --- |
| BPR | 100 | 0.370 |
| VBPR | 100 | 0.300 |