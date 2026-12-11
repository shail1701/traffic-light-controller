# Traffic-Light Controller + Mod-N Counter — Design Document

A 2-way intersection traffic-light controller built as a finite state machine (FSM), where a **mod-N counter** times each light phase. Implemented and simulated in Python.

## 1. Problem
- Control the lights of a 2-way intersection (North–South and East–West)
- Both directions must never be green at the same time
- Each phase must last a fixed number of clock ticks

## 2. Inputs and Outputs
| Signal | Direction | Description |
|---|---|---|
| `clk` | Input | One tick = one time unit |
| `reset` | Input | Returns to state S0, counter = 0 |
| `NS` | Output | North–South light: RED / YELLOW / GREEN |
| `EW` | Output | East–West light: RED / YELLOW / GREEN |

## 3. Mod-N Counter
- Counts `0, 1, ..., N-1`, then wraps back to `0`
- Formula: `next = (value + 1) mod N`
- Output `terminal` is `1` when `value == N-1`
- `reset` sets `value = 0`
- Example, N = 4: `0 → 1 → 2 → 3 → 0 → 1 ...`

## 4. FSM Design
### State table
| State | NS | EW | N (ticks) | Next state |
|---|---|---|---|---|
| S0 | GREEN | RED | 10 | S1 |
| S1 | YELLOW | RED | 3 | S2 |
| S2 | RED | GREEN | 10 | S3 |
| S3 | RED | YELLOW | 3 | S0 |

### State diagram
```
      terminal              terminal
  ┌──────────────┐      ┌──────────────┐
  │              ▼      │              ▼
 [S0 NS-G] ──► [S1 NS-Y] ──► [S2 EW-G] ──► [S3 EW-Y]
  ▲                                           │
  └───────────────── terminal ────────────────┘
```

### Transition logic (algorithm)
- On reset: state = S0, counter = 0
- On every clock tick:
  - If `counter.terminal` is true:
    - state = next state
    - load counter with the new state's N, value = 0
  - Else:
    - counter increments (mod N)
- Lights are a function of the state only (Moore machine)

## 5. Timing
- Full cycle = 10 + 3 + 10 + 3 = **26 ticks**
- Green = 10 ticks, Yellow = 3 ticks (red time is implied by the other direction)
- N per state is a table entry, so timings can be changed without altering the logic

## 6. Safety Properties
- NS and EW are never GREEN together (verified by test over 200 ticks)
- A GREEN is always followed by YELLOW before RED
- Every state is reachable and the cycle always returns to S0

## 7. Implementation
| File | Purpose |
|---|---|
| `mod_n_counter.py` | `ModNCounter` class |
| `traffic_light.py` | FSM controller + `simulate()` |
| `test_traffic_light.py` | Unit tests |
| `simulation_output.txt` | Tick-by-tick log of two full cycles |
| `test_results.txt` | Test run output |

Run:
```bash
python traffic_light.py          # prints simulation
python -m unittest -v            # runs tests
```

## 8. Testing and Results
- 6 tests, all pass (see `test_results.txt`)
- Counter wraps correctly and `terminal` fires only at N-1
- Full cycle matches the state table: S1 starts at tick 10, S2 at 13, S3 at 23, back to S0 at 26
- Reset returns to S0 with counter 0

Sample output:
```
tick | state | count | NS     | EW
   0 | S0    |     0 | GREEN  | RED
   9 | S0    |     9 | GREEN  | RED
  10 | S1    |     0 | YELLOW | RED
  13 | S2    |     0 | RED    | GREEN
  23 | S3    |     0 | RED    | YELLOW
  26 | S0    |     0 | GREEN  | RED
```

## 9. Limitations and Future Work
- Fixed timing, no traffic sensors
- No all-red clearance interval
- Possible extensions: pedestrian button, vehicle sensors, night/flashing mode, hardware version in Verilog or on a microcontroller

## 10. Conclusion
A mod-N counter provides the timing and a 4-state FSM provides the sequencing. Together they give a simple, safe, easily adjustable traffic-light controller.
