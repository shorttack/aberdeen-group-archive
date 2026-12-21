# FLORIDA Response-Time Model, v1

Kastner IT Research Archive · FLORIDA collection · December 20, 2026

Files in `FLORIDA/models/`:

- `florida_response_time_model_v1.py` is the model. It writes its results with `--json`.
- `florida_response_time_model_v1.json` holds the inputs, their sources and the results.
- `FLORIDA-RESPONSE-TIME-MODEL_v1.html` is the self-contained interactive page. It checks itself against the JSON.
- `FLORIDA-RESPONSE-TIME-MODEL_v1.template.html` and `build_response_time_page_v1.py` rebuild that page.

To rebuild:

```bash
cd ~/Desktop/Archive/aberdeen-group-archive/FLORIDA/models
/usr/local/bin/python3 florida_response_time_model_v1.py --json florida_response_time_model_v1.json
/usr/local/bin/python3 build_response_time_page_v1.py
```

Cite as: Kastner IT Research Archive, FLORIDA response-time model, v1 (December 20, 2026), `FLORIDA/models/`.

## What it models

The model follows one caseworker screen. The screen is EDS's "generic transaction": 247 characters in, 781 out, and 0.4 second of host processing. The model shows the screen three ways:

1. As bid in 1988, with four network hops.
2. As built after Amendment 3, with two hops.
3. As measured on May 13, 1992.

The model is arithmetic on figures in the record. It adds one textbook queueing formula, labeled as an illustration. It is not a simulation of FLORIDA's IMS regions.

## Inputs and sources

| Input | Value | Source |
|---|---|---|
| Generic transaction size | 247 characters in, 781 out | EDS proposal, "Transaction Characteristics", Reel 2573 p. 1277 (page image read Dec. 20, 2026) |
| Host processing | 0.4 s per transaction | Same page; budget on p. 1276 |
| Serialization rates | 1,200 char/s at 9600 bps; 7,000 char/s at 56 Kbps | Reel 2573 p. 1275 |
| Routing, backbone, queuing | 0.1 s, 0.1 s, 0.5 s | Reel 2573 p. 1276 ("An additional .5 seconds is used for possible queuing time") |
| Design target | 3.6 s at the 95th percentile, including 0.4 s processing | Reel 2573 p. 1276 |
| Bid network | Four hops. 9600 bps from the terminal controller to the district node, then 56 Kbps SUNCOM to Tallahassee, and the same two hops back | Reel 2573 p. 1273 |
| As-built network | Two hops, terminal controller to the Tallahassee host and back | Kastner's description. Amendment 3 kept "the connectivity of the district equipment" and added 56 Kbps district circuits (Reel 2573 pp. 1336–1337) |
| As-built line rate | 9600 bps by default; 56 Kbps selectable | Inference. The equipment list (Reel 2573 p. 393) gives modem counts but no per-line speeds |
| Amendment 3 projection | Under 1 s internal, about 1.5 s network, 2.5 s average; 300J at about 80% at peak | Reel 2573 pp. 1336, 1338 |
| Transactions per screen | One modeled, two actual | Final Report p. 7, Reel 2574 p. 1685 |
| Measured network | 1.5 s round trip on the benchmark day | Kalmes, TT 1592, Reel 2574 p. 1590 (image read). The Dec. 1992 Capacity Review gives 1.5 to 2 s (Reel 2573 p. 918) |
| Measured end to end | 2.8 min = 168 s average, May 13, 1992 | Auditor General Report 12061 ¶53 |
| Other figures charted | RFP 1–8 s at 95% (Reel 2573 pp. 276–277, 1329); benchmark NPM operator time 3.17 s (pp. 1351, 1355); 8 s (Jan. 1994), 4 s (June 1994) and 3 s (Dec. 1994) | Press figures: [Tampa Bay Times, Sept. 15, 1995](https://www.tampabay.com/archive/1995/09/15/hrs-supercomputer-can-t-hack-it-report-says/) |

## Results

| Result | Value |
|---|---|
| As bid: serialization over four hops (0.206 + 0.035 + 0.112 + 0.651) | 1.004 s |
| As bid: itemized network | 1.704 s |
| As bid: itemized total, with 0.4 s host | 2.104 s |
| As bid: left unitemized against the 3.6 s target | 1.496 s |
| As built: serialization over two hops at 9600 bps | 0.857 s |
| As built: itemized network | 1.457 s (1.5 s projected by EDS; 1.5 s measured) |
| As built: screen with one transaction | 1.857 s |
| As built: screen with two transactions, before queueing | 2.257 s |
| As built at 56 Kbps: network | 0.747 s, below every measured figure |
| Host service per screen | 0.4 s modeled; 0.8 s actual |
| Offered load on the 300J the Amendment 3 model put at 80% | 160% |
| May 13, 1992: host share (168 − 1.5) | 166.5 s (range 166.0–166.5 s) |
| Host share ÷ the bid's 0.4 s | 416× (2.62 orders of magnitude) |
| Host share ÷ two transactions at 0.4 s | 208× |
| Host share ÷ Amendment 3's under-1 s | about 166× |
| End to end ÷ 3.6 s target, ÷ 2.5 s average, ÷ 8 s RFP maximum | 47×, 67×, 21× |
| M/M/1 illustration, S = 0.8 s: utilization implied by 166.5 s | 99.52% |

## Findings

1. Two of these figures are close: the bid's 1.7-second network and the 1.46-second network computed for the two hops as built. The as-built figure also matches both EDS's 1.5-second projection and Kalmes's 1.5-second measurement. The network was not the failure.
2. CRIS-E's two internal transactions per screen doubled the host work. On a machine modeled at 80 percent busy at peak, that offered 160 percent, and above 100 percent no steady state exists.
3. The May 1992 host share is about 416 times the bid's 0.4 second. That is between two and three orders of magnitude, not three. The two-to-one accounts for a factor of 2. The remaining factor of about 208 is queueing at a saturated host.
4. The M/M/1 curve shows the shape of that failure. It is not a measurement: real IMS message regions, priorities and lock waits differ from a single-server queue.

## Wording the papers may use

These sentences are queued as PENDING-CHANGES row 187 and are not yet applied:

- "As bid, a generic transaction of 247 characters in and 781 out spent about 1.0 second in serialization over four hops, and EDS's itemized budget comes to 2.1 seconds against its 3.6-second design target."
- "As built, with two hops to the Tallahassee host, the same screen's network time computes to about 1.5 seconds, matching the 1.5 seconds EDS projected and Kalmes reported for the benchmark day."
- "Two internal transactions per screen doubled the host work per screen, from 0.4 to 0.8 second. On the 300J that the Amendment 3 model put at 80 percent busy at peak, that offered 160 percent."
- "Of the 2.8 minutes measured on May 13, 1992, about 166 seconds was at the host. That is about 400 times the bid's 0.4 second of processing, between two and three orders of magnitude."

## Limits

- The as-built line rate is an inference.
- The generic transaction is EDS's sizing case, not a measured CRIS-E screen.
- The 0.5-second queuing figure is an allowance, not a measurement.
- The 166.5-second host share treats the network as fixed at its measured value.
- The Kalmes quotation is the agent's image reading and needs Kastner's image check before print.
