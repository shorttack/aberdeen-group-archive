#!/usr/local/bin/python3
"""apply_source_corrections_v2.py - three more records found wrong once fuller originals turned up on 2026-12-24.

Uses apply_source_corrections_v1.py unchanged with its own list: dry-run by default, --commit backs up first,
exact old value required, old value kept in notes, no rows, columns or scores changed.
"""
import apply_source_corrections_v1 as v1
v1.UNPROVEN = {}
v1.FIX = {
 "2002-the-new-hp-stands-up-to-be-counted-psk-35453a": {"007": ("Bluestone J2EE middleware identified as HP enterprise software platform strength",
  "HP folded its hand on middleware infrastructure software, writing off its Bluestone investment and making a deal with BEA Systems; Aberdeen calls it the right choice", None, "The paper reports HP's exit from this market, not a strength")},
 "aberdeen-1996-bulls-sagister-datacenterdisciplined-unix-businesscritical-applications": {"024": ("Two-fold challenge: (1) convincing experienced UNIX users of operational cost savings; (2) convincing mainframe users that UNIX operational problems are real",
  "Two-fold challenge: (1) convincing experienced UNIX users of operational cost savings; (2) convincing inexperienced UNIX users that UNIX operational problems are real", None, None)},
 "aberdeen-1996-advanced-planning-engines-white-paper": {"027": ("peoplesoft_oracle_sap_baan_computer_associates", "peoplesoft_oracle_ssa_sap_computer_associates_american_software", None, None)}}
if __name__ == "__main__": v1.main()
