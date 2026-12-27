# Reference Gift Index Audit

**Audit date:** 2026-12-27  
**Source file:** `catalog/REFERENCE_GIFT_INDEX.json`

## Structural results

| Check | Result |
|---|---:|
| Declared entry count | 1,687 |
| Actual entry count | 1,687 |
| Unique reference IDs | 1,687 |
| Unique mapped TIKORA asset IDs | 1,687 |
| Duplicate reference IDs | 0 |
| Duplicate TIKORA asset IDs | 0 |
| Entries missing required reference/mapping fields | 0 |

## Reference groupings

| Source tier | Entries |
|---|---:|
| Starter | 231 |
| Classic | 212 |
| Premium | 629 |
| Elite | 615 |
| **Total** | **1,687** |

The source index also contains six source categories. Tier/category values are retained only as research metadata and do not determine TIKORA coin pricing, product naming, or production status.

## Production boundary

The index maps each source reference to a stable TIKORA asset ID, but the 1,687 records are not 1,687 finished original assets. The source gift name, reference animation key, reference detail URL and source tier are retained for internal research. TIKORA display names and original art direction must be independently authored. No source animation, model, logo, audio or other protected expression is included in this metadata index.

The catalogue validator checks that the declared count matches the actual array length, that reference and mapped asset IDs are unique, that required mapping fields exist, and that reference-only metadata cannot be promoted to a production status by itself.
