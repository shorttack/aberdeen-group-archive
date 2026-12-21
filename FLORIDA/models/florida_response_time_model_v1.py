#!/usr/local/bin/python3
"""FLORIDA response-time model, v1 (December 20, 2026).

Combines, for one caseworker screen (EDS's "generic transaction"):
  1. the network hops: four as bid (terminal controller -> district node -> Tallahassee and back),
     two as built after Contract Amendment 3 (controller -> Tallahassee host and back);
  2. EDS's 0.4 second of host processing per transaction;
  3. CRIS-E's two internal IMS transactions per screen, against the model's one;
  4. the measured outcomes, chiefly the May 13, 1992 manual test that averaged 2.8 minutes.

Every input carries its source. Arithmetic is the archive's ("computed"); the queueing
section is an illustration (M/M/1), not a reconstruction of FLORIDA's measured queues.

Usage:
  /usr/local/bin/python3 florida_response_time_model_v1.py            # print the tables
  /usr/local/bin/python3 florida_response_time_model_v1.py --json OUT # also write results JSON
The companion page FLORIDA-RESPONSE-TIME-MODEL_v1.html implements the same arithmetic in
JavaScript and checks itself against the JSON values embedded from this script.
"""
import json, math, sys

# ---------------------------------------------------------------- inputs, with sources
INPUTS = {
    "chars_in": (247, "Generic transaction, characters in (to the CPU). EDS proposal, 'Transaction Characteristics', p. IX-F-19 exhibit, Reel 2573 p. 1277 (page image read Dec. 20, 2026)"),
    "chars_out": (781, "Generic transaction, characters out (to the terminal). Same exhibit, Reel 2573 p. 1277"),
    "cps_9600": (1200, "Character serialization at 9600 bps: 'estimated at 1200 characters per second'. EDS proposal p. IX-F-18, Reel 2573 p. 1275"),
    "cps_56k": (7000, "Character serialization at 56 Kbps: '7000 characters per second'. Same page, Reel 2573 p. 1275"),
    "routing_s": (0.1, "Distributed routing time for pass-through transactions, '.1 seconds'. EDS proposal p. IX-F-19, Reel 2573 p. 1276"),
    "backbone_s": (0.1, "Backbone transport, 'the maximum transport time for SUNCOM stated in the RFP of .1 second'. Reel 2573 p. 1276"),
    "queue_allow_s": (0.5, "'An additional .5 seconds is used for possible queuing time'. Reel 2573 p. 1276 (Kastner's reading; the OCR gives '5')"),
    "host_s_per_txn": (0.4, "Host processing, generic transaction, '.4'. Reel 2573 pp. 1276-1277; from SNAP/SHOT (p. 1275)"),
    "design_p95_s": (3.6, "Network design target: '95th percentile for this generic transaction of 3.6 seconds (including .4 seconds processing time)'. Reel 2573 p. 1276"),
    "txn_per_screen_model": (1, "The 1988-1990 models: one internal transaction per screen. Final Report p. 34 (Reel 2574 p. 1712); Kalmes Tr. 33 (Reel 2573 p. 1914)"),
    "txn_per_screen_actual": (2, "CRIS-E 'was generating two internal transactions, not one, for every screen'. Final Report pp. 7, 24 (Reel 2574 pp. 1685, 1702)"),
    "a3_host_s": (1.0, "Amendment 3 SNAP/SHOT run for the 300J: internal response 'less than 1 second for any kind of transaction' (upper bound used). Reel 2573 p. 1336"),
    "a3_network_s": (1.5, "Amendment 3: 'add approximately 1.5 seconds for network delay'; 'An average network delay ... will be 1.5 seconds'. Reel 2573 pp. 1336, 1338"),
    "a3_avg_s": (2.5, "Amendment 3: 'average external response time of 2.5 seconds'. Reel 2573 p. 1336"),
    "a3_peak_util": (0.80, "Amendment 3: the 300J model 'showed approximately 80 percent utilization at peak load' at 1993+20% volumes. Reel 2573 p. 1336"),
    "net_measured_s": (1.5, "Kalmes, final hearing: network time on the benchmark day 'was running one and a half seconds' ... 'That should have been both ways'. TT 1592, Reel 2574 p. 1590 (page image read Dec. 20, 2026)"),
    "net_review_lo_s": (1.5, "Capacity Review, Dec. 1992: 'Telecommunications times would add another 1.5 to 2 seconds per transaction'. Reel 2573 p. 918"),
    "net_review_hi_s": (2.0, "Same, upper end. Reel 2573 p. 918"),
    "measured_may1992_s": (168.0, "Manual response-time test, May 13, 1992: average 2.8 minutes (168 s), keystroke to screen. Auditor General Report No. 12061, para. 53"),
    "npm_bench_avg_s": (3.17, "Benchmark, March 13, 1992, 12:00-3:00 p.m.: NPM average 'Operator time' 3.17 s overall. Reel 2573 pp. 1351, 1355"),
    "rfp_lo_s": (1.0, "RFP s. 7.32.4 standards, 1 to 8 seconds at 95 percent (screen/page 1 s, raised to 3 s by Amendment 3). Reel 2573 pp. 276-277, 1329; AG 12061 para. 51"),
    "rfp_hi_s": (8.0, "Same, case assessment 8 s"),
}
V = {k: v[0] for k, v in INPUTS.items()}


def compute(v, asbuilt_cps=None):
    """Return every result the papers may cite. asbuilt_cps: the as-built hop's line rate
    (default the proposal's 9600 bps rate; see NOTE_ASBUILT)."""
    cps_ab = v["cps_9600"] if asbuilt_cps is None else asbuilt_cps
    r = {}
    # 1. As bid: four hops
    hops_bid = [
        ("terminal controller to district node, 9600 bps", v["chars_in"] / v["cps_9600"]),
        ("district node to Tallahassee, 56 Kbps SUNCOM", v["chars_in"] / v["cps_56k"]),
        ("Tallahassee to district node, 56 Kbps SUNCOM", v["chars_out"] / v["cps_56k"]),
        ("district node to terminal controller, 9600 bps", v["chars_out"] / v["cps_9600"]),
    ]
    r["bid_hops"] = [(n, round(t, 3)) for n, t in hops_bid]
    r["bid_serialization_s"] = sum(t for _, t in hops_bid)
    r["bid_network_itemized_s"] = r["bid_serialization_s"] + v["routing_s"] + v["backbone_s"] + v["queue_allow_s"]
    r["bid_total_itemized_s"] = r["bid_network_itemized_s"] + v["host_s_per_txn"] * v["txn_per_screen_model"]
    r["bid_unitemized_margin_s"] = v["design_p95_s"] - r["bid_total_itemized_s"]
    # 2. As built: two hops (Kastner); district routing gone with the 9370s
    hops_ab = [
        ("terminal controller to Tallahassee host", v["chars_in"] / cps_ab),
        ("Tallahassee host to terminal controller", v["chars_out"] / cps_ab),
    ]
    r["asbuilt_cps"] = cps_ab
    r["asbuilt_hops"] = [(n, round(t, 3)) for n, t in hops_ab]
    r["asbuilt_serialization_s"] = sum(t for _, t in hops_ab)
    r["asbuilt_network_itemized_s"] = r["asbuilt_serialization_s"] + v["backbone_s"] + v["queue_allow_s"]
    r["asbuilt_total_model_1txn_s"] = r["asbuilt_network_itemized_s"] + v["host_s_per_txn"] * v["txn_per_screen_model"]
    r["asbuilt_total_model_2txn_s"] = r["asbuilt_network_itemized_s"] + v["host_s_per_txn"] * v["txn_per_screen_actual"]
    # 3. Two transactions per screen: service time and offered load
    r["host_service_per_screen_modeled_s"] = v["host_s_per_txn"] * v["txn_per_screen_model"]
    r["host_service_per_screen_actual_s"] = v["host_s_per_txn"] * v["txn_per_screen_actual"]
    r["offered_util_on_modeled_300J"] = v["a3_peak_util"] * v["txn_per_screen_actual"] / v["txn_per_screen_model"]
    # 4. The May 13, 1992 test, decomposed
    r["may1992_host_share_s"] = v["measured_may1992_s"] - v["net_measured_s"]
    r["may1992_host_share_range_s"] = (v["measured_may1992_s"] - v["net_review_hi_s"], v["measured_may1992_s"] - v["net_review_lo_s"])
    r["factor_vs_bid_0p4"] = r["may1992_host_share_s"] / v["host_s_per_txn"]
    r["factor_vs_two_txn"] = r["may1992_host_share_s"] / r["host_service_per_screen_actual_s"]
    r["factor_vs_a3_host"] = r["may1992_host_share_s"] / v["a3_host_s"]
    r["orders_of_magnitude_vs_bid"] = math.log10(r["factor_vs_bid_0p4"])
    r["factor_total_vs_bid_p95"] = v["measured_may1992_s"] / v["design_p95_s"]
    r["factor_total_vs_a3_avg"] = v["measured_may1992_s"] / v["a3_avg_s"]
    r["factor_total_vs_rfp_hi"] = v["measured_may1992_s"] / v["rfp_hi_s"]
    # 5. Queueing illustration (M/M/1): R = S / (1 - rho)
    S = r["host_service_per_screen_actual_s"]
    r["mm1_rho_implied"] = 1 - S / r["may1992_host_share_s"]
    r["mm1_curve"] = [(rho, round(S / (1 - rho), 2)) for rho in (0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99, 0.995)]
    # network sensitivity: the as-built hop at 56 Kbps
    r["asbuilt_network_at_56k_s"] = (v["chars_in"] + v["chars_out"]) / v["cps_56k"] + v["backbone_s"] + v["queue_allow_s"]
    return r


NOTE_ASBUILT = ("As built, a screen made two hops, terminal controller to the Tallahassee host and back "
                "(Kastner). Amendment 3 removed processing from the district nodes 'without removing the "
                "connectivity of the district equipment' and added a 56 Kbps circuit to each district node "
                "(Reel 2573 pp. 1336-1337). The as-built hop is costed at the proposal's 9600 bps rate "
                "(inference); at 56 Kbps the network falls to about 0.75 s, below every measured figure.")


def fmt(x, d=3):
    return f"{x:.{d}f}"


def main():
    r = compute(V)
    print("FLORIDA response-time model v1 (one screen = EDS's generic transaction, 247 chars in / 781 out)\n")
    print("1. AS BID, four hops")
    for n, t in r["bid_hops"]:
        print(f"   {n:52s} {fmt(t)} s")
    print(f"   serialization {fmt(r['bid_serialization_s'])} + routing 0.1 + backbone 0.1 + queuing 0.5 = network {fmt(r['bid_network_itemized_s'])} s")
    print(f"   + host 0.4 x 1 transaction = itemized {fmt(r['bid_total_itemized_s'])} s; EDS's 95th-percentile target 3.6 s leaves {fmt(r['bid_unitemized_margin_s'])} s unitemized")
    print("\n2. AS BUILT, two hops (" + NOTE_ASBUILT[:60] + "...)")
    for n, t in r["asbuilt_hops"]:
        print(f"   {n:52s} {fmt(t)} s")
    print(f"   network itemized {fmt(r['asbuilt_network_itemized_s'])} s (Amendment 3 said ~1.5; Kalmes measured 1.5 on the benchmark day; Dec. 1992 review 1.5-2)")
    print(f"   modeled screen: 1 transaction {fmt(r['asbuilt_total_model_1txn_s'])} s; 2 transactions, no queueing {fmt(r['asbuilt_total_model_2txn_s'])} s (Amendment 3 claimed 2.5)")
    print("\n3. TWO TRANSACTIONS PER SCREEN")
    print(f"   host service per screen: modeled {fmt(r['host_service_per_screen_modeled_s'],1)} s, actual {fmt(r['host_service_per_screen_actual_s'],1)} s")
    print(f"   offered utilization on the 300J the Amendment 3 model put at 80% at peak: {r['offered_util_on_modeled_300J']*100:.0f}%")
    print("\n4. MAY 13, 1992: 168 s average, keystroke to screen")
    lo, hi = r["may1992_host_share_range_s"]
    print(f"   less 1.5 s measured network = host share {fmt(r['may1992_host_share_s'],1)} s (range {lo:.1f}-{hi:.1f})")
    print(f"   = {r['factor_vs_bid_0p4']:.0f} x the bid's 0.4 s ({r['orders_of_magnitude_vs_bid']:.2f} orders of magnitude); "
          f"{r['factor_vs_two_txn']:.0f} x two transactions at 0.4 s; {r['factor_vs_a3_host']:.0f} x Amendment 3's <1 s")
    print(f"   end to end: {r['factor_total_vs_bid_p95']:.0f} x the 3.6 s design target; {r['factor_total_vs_a3_avg']:.0f} x Amendment 3's 2.5 s; {r['factor_total_vs_rfp_hi']:.0f} x the RFP's loosest 8 s")
    print("\n5. QUEUEING ILLUSTRATION (M/M/1, S = 0.8 s per screen)")
    print("   " + "  ".join(f"rho {rho:.3g}: {R:g} s" for rho, R in r["mm1_curve"]))
    print(f"   host share of 166.5 s implies rho = {r['mm1_rho_implied']:.4f}: a host at saturation (illustration)")
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        json.dump({"model": "florida_response_time_model_v1", "inputs": {k: {"value": a, "source": b} for k, (a, b) in INPUTS.items()},
                   "note_asbuilt": NOTE_ASBUILT, "results": r}, open(out, "w"), indent=2)
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
