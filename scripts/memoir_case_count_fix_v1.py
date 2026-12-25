#!/usr/bin/env python3
"""Memoir Volume 1 timeline: "~40 engagements" becomes "a half-dozen cases" (Pete, 2026-12-23).

Source: Kastner litigation biography, 2007 version, which lists six cases. Reuses memoir_safeway_fix_v1.py for the
file list, EPUB handling, backups and dry-run behaviour. Existing scores are not changed.
"""
import memoir_safeway_fix_v1 as m
m.TEXT = [("~40 engagements; Safeway", "A half-dozen cases; Safeway")]
m.N = "Count corrected 2026-12-23 by Pete Kastner; his 2007 litigation biography lists six cases."
T = m.TL + "-OBS-"
m.O = {
 T + "048": dict(year_observed="1992", metric_value="Kastner began independent expert witness practice in 1992, running parallel to Aberdeen through 2015; a half-dozen cases in total."),
 T + "049": dict(year_observed="1992", metric_name="Expert witness case count", metric_value="A half-dozen expert witness cases from 1992 to 2015."),
}
if __name__ == "__main__": m.main()
