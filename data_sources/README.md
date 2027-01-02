# data_sources

Processed source bundles (`*_processed.zip`) from the original ingest passes over the Aberdeen document collections. They are kept so the studies can be traced back to the batches they were built from.

## Aberdeen publications, 1988 to 1998

`aberdeen_publications_1988_1998.csv` lists the 1,065 publications in Peter Kastner's own record of what Aberdeen Group published from 1988 to December 1998, transcribed from a spreadsheet printed to PDF. Titles, authors, types and dates are as printed, including typing errors. The list has no entries for 1989. The last four entries are dated March 1988 in error; the publications are from 1996 and 1997.

`in_archive` is `yes` when the archive holds the publication or its web abstract; `copy` says which. After an ingest, update it with `scripts/check_publications_list_v3.py`. The status `abstract only, no further action` marks a publication whose full text has not been found and whose web abstract is already held inside one of the bulk "Abstracts" studies; there is nothing left to ingest for it.
