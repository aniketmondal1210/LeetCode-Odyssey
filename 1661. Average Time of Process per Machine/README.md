# Average Time of Process per Machine

## Problem Description

Given the `Activity` table recording `'start'` and `'end'` timestamps for processes running on factory machines, compute the average completion time per machine.

For each `(machine_id, process_id)` pair:
- Completion time is `end.timestamp - start.timestamp`.
- For each `machine_id`, `processing_time` is the average of these completion times across all processes run on that machine, rounded to **3 decimal places**.

Return `machine_id` and `processing_time` in any order.

### Schema

- **`Activity`**
  - `(machine_id, process_id, activity_type)` is the composite primary key.
  - `activity_type` is an enum with values `'start'` and `'end'`.
  - `timestamp` is a float in seconds; every `(machine_id, process_id)` pair has both a `'start'` and an `'end'` entry with `start <= end`.

---

## Example

### Example 1
- **Input:**
  - `Activity`:
    - Machine `0`: process `0` (`0.712` $\rightarrow$ `1.520`), process `1` (`3.140` $\rightarrow$ `4.120`)
    - Machine `1`: process `0` (`0.550` $\rightarrow$ `1.550`), process `1` (`0.430` $\rightarrow$ `1.420`)
    - Machine `2`: process `0` (`4.100` $\rightarrow$ `4.512`), process `1` (`2.500` $\rightarrow$ `5.000`)
- **Output:**
  - `(0, 0.894)`
  - `(1, 0.995)`
  - `(2, 1.456)`
- **Explanation:**
  - Machine `0`: $((1.520 - 0.712) + (4.120 - 3.140)) / 2 = 0.894$
  - Machine `1`: $((1.550 - 0.550) + (1.420 - 0.430)) / 2 = 0.995$
  - Machine `2`: $((4.512 - 4.100) + (5.000 - 2.500)) / 2 = 1.456$

---
