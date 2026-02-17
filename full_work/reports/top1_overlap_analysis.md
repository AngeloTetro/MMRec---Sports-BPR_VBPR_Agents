# Top1 overlap & differences (200 rows + full csv)

## 200-row subsets (best+worst)

### BPR

- Rows: 100 (best=50, worst=50)
- Unique users: 100
- Unique items: 62

**Top1 score summary**

| split | mean | median | min | max |
| --- | ---: | ---: | ---: | ---: |
| best | 7.992 | 7.915 | 7.401 | 9.082 |
| worst | 1.080 | 1.096 | 0.897 | 1.146 |

**Top repeated items (top 10)**

| item_id | count | share |
| --- | ---: | ---: |
| 7101 | 21 | 21.00% |
| 14763 | 14 | 14.00% |
| 7950 | 2 | 2.00% |
| 4786 | 2 | 2.00% |
| 15747 | 2 | 2.00% |
| 8528 | 2 | 2.00% |
| 5642 | 2 | 2.00% |
| 17571 | 1 | 1.00% |
| 2277 | 1 | 1.00% |
| 9067 | 1 | 1.00% |

### VBPR

- Rows: 100 (best=50, worst=50)
- Unique users: 100
- Unique items: 76

**Top1 score summary**

| split | mean | median | min | max |
| --- | ---: | ---: | ---: | ---: |
| best | 4.448 | 4.438 | 4.369 | 4.633 |
| worst | 1.845 | 1.860 | 1.693 | 1.910 |

**Top repeated items (top 10)**

| item_id | count | share |
| --- | ---: | ---: |
| 14763 | 10 | 10.00% |
| 17571 | 5 | 5.00% |
| 9735 | 4 | 4.00% |
| 7101 | 3 | 3.00% |
| 9478 | 2 | 2.00% |
| 517 | 2 | 2.00% |
| 5101 | 2 | 2.00% |
| 4068 | 2 | 2.00% |
| 14503 | 2 | 2.00% |
| 7950 | 2 | 2.00% |

## 200-row cross-model overlap

| set | BPR | VBPR | overlap | Jaccard |
| --- | ---: | ---: | ---: | ---: |
| users | 100 | 100 | 13 | 0.070 |
| items | 62 | 76 | 8 | 0.062 |
| pairs | 100 | 100 | 6 | 0.031 |

**Shared users (200 rows)**

- Shared users: 13
- Same item_id rate: 46.15%
- Delta top1_score (VBPR - BPR): mean=-2.865, median=-3.224

## Full top1_with_recall10 overlap

| set | BPR | VBPR | overlap | Jaccard |
| --- | ---: | ---: | ---: | ---: |
| users | 35598 | 35598 | 35598 | 1.000 |
| items | 1410 | 4081 | 1140 | 0.262 |
| pairs | 35598 | 35598 | 3650 | 0.054 |

**Shared users (full csv)**

- Shared users: 35598
- Same item_id rate: 10.25%
- Delta top1_score (VBPR - BPR): mean=-0.390, median=-0.275

**Recall@10 agreement (full csv)**

| case | count | share |
| --- | ---: | ---: |
| both=1 | 1022 | 2.87% |
| both=0 | 32742 | 91.98% |
| BPR=1, VBPR=0 | 727 | 2.04% |
| BPR=0, VBPR=1 | 1107 | 3.11% |
