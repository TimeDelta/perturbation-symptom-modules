"""Count the research records available on each endpoint of the scored table, and nothing else.

This is the data collection half of the study-volume negative control. It produces one
number per *endpoint* (one per perturbation and one per scored symptom construct), where
item 38(g) of the preregistration produces one number per *cell* (per perturbation-symptom
pair). The two are not interchangeable: a marginal count is not the sum of the pair counts,
because a pair is counted only when one text names both terms.

Counting rule, copied deliberately from item 38(g) so that the two readings are comparable:

  - a record counts when its title or abstract names the endpoint; no full text is read,
    and the rule is identical for every record of every period, so that no endpoint is
    searched more deeply than another;
  - journal records of PubMed, plus preprints under the project's preprint rule: a preprint
    counts only when it was posted within the 18 months before LAST_PUBLICATION_DATE and
    Europe PMC links it to no published version; where a published version exists, that
    record is counted once and the preprint is not;
  - records belonging to a book or a report are set aside by Europe PMC's own flag;
  - one request per endpoint to Europe PMC's REST search on www.ebi.ac.uk, paced one a
    second. HTTP 429, 500 and 503 are retried after the Retry-After delay or 10 seconds
    doubling with each attempt, and the spacing then doubles for the rest of the run up to a
    10 second ceiling (item 38(g); 500 added by decision 9.163). Any other failure - any
    other HTTP status such as 504 Gateway Time-out, a connection error or a timeout - is
    retried after 10, 20 and 30 seconds without changing the pace, the "as any other failure
    is" path the same passage names. An endpoint that still fails after its retries is
    recorded as not searched with the reason, never as zero, and reported (item 38(g),
    "Being exhaustive": docs/preregistration.md lines 3888-3890).

The search is ordered by FIRST_PDATE_D asc so the earliest first-publication-date record is
returned with the count in one request. The registered method says "ordered by first
publication date"; Europe PMC's sortable, date-typed token for that field is FIRST_PDATE_D
(the bare FIRST_PDATE is a search field, not a sort token, and the service answers it with a
503 as of 20 December 2026). FIRST_PDATE_D asc reproduces the registered ordering (earliest
first-publication date, null dates last), verified against the live service on 20 December
2026.

Nothing this script writes may enter training, a constraint, a loss, a prior or the label
selection; it is read by the negative-control reading alone. Its output is hashed so the
hash can be committed before the draw of decision 1.1, which is what keeps the reading
outcome-blind.

Usage:

    python fetch_endpoint_study_volume.py \
        --endpoints endpoints.csv \
        --output data/generated/endpoint_study_volume.csv \
        --last-publication-date 2026-12-31

`endpoints.csv` carries one row per endpoint with the columns:

    endpoint_id, endpoint_kind, query_terms

where `endpoint_kind` is one of `gene`, `drug` or `symptom_construct` and `query_terms` is
a `|`-separated list of the names to be ORed together (a gene: its HGNC approved symbol and
approved name and its previous symbols; a drug: its INN and the synonyms the evidence table
carries; a symptom construct: the construct's terms, the same list item 38(g) uses).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, asdict, fields
from datetime import date, timedelta

EUROPE_PMC_SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
SECONDS_BETWEEN_REQUESTS_AT_START = 1.0
MAXIMUM_SECONDS_BETWEEN_REQUESTS = 10.0
FIRST_BACKOFF_SECONDS = 10.0
BACKED_OFF_HTTP_STATUSES = (429, 500, 503)
MAXIMUM_ATTEMPTS_PER_ENDPOINT = 6
# Any failure that is not a backed-off status (a 504, another HTTP code, a connection error
# or a timeout) is retried after these waits, without changing the one-request-a-second pace.
OTHER_FAILURE_BACKOFF_SECONDS = (10.0, 20.0, 30.0)
PREPRINT_RECENCY_MONTHS = 18
VALID_ENDPOINT_KINDS = ("gene", "drug", "symptom_construct")


@dataclass
class EndpointStudyVolume:
    endpoint_id: str
    endpoint_kind: str
    counted_records: int | None
    counted_journal_records: int | None
    counted_recent_preprints: int | None
    earliest_counted_publication_year: int | None
    query_sent: str
    # Empty when the endpoint was searched. Otherwise the reason its request could not be
    # completed after the registered retries; the counts are then left empty, never zero
    # (item 38(g), "Being exhaustive").
    not_searched_reason: str = ""


class EndpointNotSearched(Exception):
    """An endpoint whose request could not be completed after the registered retries.

    Per docs/preregistration.md item 38(g) ("Being exhaustive"), such an endpoint is recorded
    as not searched with the reason, never as zero. The running pace reached so far is carried
    on the exception because the backed-off spacing doubles for the rest of the run whether or
    not the endpoint itself ends searched.
    """

    def __init__(self, reason: str, seconds_between_requests: float):
        super().__init__(reason)
        self.reason = reason
        self.seconds_between_requests = seconds_between_requests


def named_group(query_terms: list[str], gene_annotation_symbol: str | None) -> str:
    """The OR group both queries match on: the endpoint's names in title or abstract, and,
    where a gene symbol is given, Europe PMC's gene annotation for that symbol as well.

    The annotation term is the owner's ruling of 24 December 2026 ("Just do it now so there's
    not as much to add to the ceiling"), taken after being shown that it raises a gene's count
    by between 1.00x and 8.73x unevenly and leaves drugs and symptom constructs untouched. It
    is off unless --gene-annotation-field is given, so the counts of 20 December 2026 and their
    registered hash stay reproducible by this same script.
    """
    if not query_terms:
        raise ValueError("an endpoint needs at least one query term")
    terms = [f'TITLE_ABS:"{term}"' for term in query_terms]
    if gene_annotation_symbol:
        terms.append(f'GENE_PROTEIN:"{gene_annotation_symbol}"')
    return " OR ".join(terms)


def build_endpoint_query(query_terms: list[str], last_publication_date: date,
                         gene_annotation_symbol: str | None = None) -> str:
    """Build the Europe PMC query for one endpoint.

    The endpoint's names are ORed inside TITLE_ABS, which restricts the match to the title
    and the abstract. Book and report records are excluded by source and publication type.
    The upper bound on the publication date is fixed so that a count can be reproduced.
    """
    named_in_title_or_abstract = named_group(query_terms, gene_annotation_symbol)
    return (
        f"({named_in_title_or_abstract})"
        f' AND (SRC:"MED" OR SRC:"PPR")'
        f' AND PUB_TYPE:"Journal Article"'
        f" AND (FIRST_PDATE:[1946-01-01 TO {last_publication_date.isoformat()}])"
    )


def request_europe_pmc(query: str, page_size: int = 1) -> dict:
    """One search request. Raises urllib.error for the caller to classify.

    Ordered by FIRST_PDATE_D asc (the date-typed sort token for first publication date) so
    the earliest first-publication-date record returns with the count; see the module
    docstring on why the bare FIRST_PDATE sort is not used.
    """
    parameters = urllib.parse.urlencode(
        {
            "query": query,
            "format": "json",
            "pageSize": page_size,
            "sort": "FIRST_PDATE_D asc",
            "resultType": "lite",
        }
    )
    request = urllib.request.Request(
        f"{EUROPE_PMC_SEARCH_URL}?{parameters}",
        headers={"Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def seconds_to_wait_after_refusal(
    http_error, attempts_already_made: int
) -> float:
    """The delay item 38(g) registers for a backed-off status: Retry-After if the service
    gives one, else 10s doubling with each attempt."""
    retry_after_header = None
    if getattr(http_error, "headers", None) is not None:
        retry_after_header = http_error.headers.get("Retry-After")
    if retry_after_header is not None:
        try:
            return float(retry_after_header)
        except ValueError:
            pass
    return FIRST_BACKOFF_SECONDS * (2 ** max(0, attempts_already_made - 1))


def request_with_registered_retries(
    query: str, seconds_between_requests: float
) -> tuple[dict, float]:
    """One search request under item 38(g)'s retry policy; returns (answer, pace).

    HTTP 429, 500 and 503 (BACKED_OFF_HTTP_STATUSES): retried after Retry-After or 10s
    doubling with each attempt, and the inter-request spacing then doubles for the rest of
    the run up to MAXIMUM_SECONDS_BETWEEN_REQUESTS, for up to MAXIMUM_ATTEMPTS_PER_ENDPOINT
    attempts (500 added by decision 9.163).

    Any other failure - any other HTTP status (e.g. 504 Gateway Time-out), a connection error
    or a timeout - is retried after OTHER_FAILURE_BACKOFF_SECONDS (10, 20, 30 s), the pace
    unchanged, the "as any other failure is" path item 38(g) names.

    When a class of failure exhausts its retries the request is given up with
    EndpointNotSearched, so the caller records the endpoint as not searched with the reason,
    never as zero.
    """
    backed_off_attempts = 0
    other_attempts = 0
    while True:
        try:
            return request_europe_pmc(query), seconds_between_requests
        except urllib.error.HTTPError as http_error:
            if http_error.code in BACKED_OFF_HTTP_STATUSES:
                backed_off_attempts += 1
                if backed_off_attempts >= MAXIMUM_ATTEMPTS_PER_ENDPOINT:
                    raise EndpointNotSearched(
                        f"HTTP {http_error.code} after {backed_off_attempts} backed-off attempts",
                        seconds_between_requests,
                    )
                time.sleep(seconds_to_wait_after_refusal(http_error, backed_off_attempts))
                seconds_between_requests = min(
                    seconds_between_requests * 2, MAXIMUM_SECONDS_BETWEEN_REQUESTS
                )
            else:
                other_attempts += 1
                if other_attempts > len(OTHER_FAILURE_BACKOFF_SECONDS):
                    raise EndpointNotSearched(
                        f"HTTP {http_error.code} after {other_attempts} attempts",
                        seconds_between_requests,
                    )
                time.sleep(OTHER_FAILURE_BACKOFF_SECONDS[other_attempts - 1])
        except (urllib.error.URLError, TimeoutError, OSError) as other_error:
            other_attempts += 1
            if other_attempts > len(OTHER_FAILURE_BACKOFF_SECONDS):
                raise EndpointNotSearched(
                    f"{type(other_error).__name__} after {other_attempts} attempts: {other_error}",
                    seconds_between_requests,
                )
            time.sleep(OTHER_FAILURE_BACKOFF_SECONDS[other_attempts - 1])


def _not_searched(
    endpoint_id: str, endpoint_kind: str, query: str, reason: str
) -> EndpointStudyVolume:
    return EndpointStudyVolume(
        endpoint_id=endpoint_id,
        endpoint_kind=endpoint_kind,
        counted_records=None,
        counted_journal_records=None,
        counted_recent_preprints=None,
        earliest_counted_publication_year=None,
        query_sent=query,
        not_searched_reason=reason,
    )


def count_records_for_endpoint(
    endpoint_id: str,
    endpoint_kind: str,
    query_terms: list[str],
    last_publication_date: date,
    seconds_between_requests: float,
    gene_annotation_symbol: str | None = None,
) -> tuple[EndpointStudyVolume, float]:
    """Return one endpoint's counts and the pacing to use for the rest of the run.

    The pacing is returned rather than kept in a global, because item 38(g) requires that
    once the service has refused a request the spacing doubles for the rest of the run. If
    either the journal or the preprint request cannot be completed after its retries, the
    endpoint is recorded as not searched (never as zero) and the run continues.
    """
    query = build_endpoint_query(query_terms, last_publication_date, gene_annotation_symbol)

    try:
        journal_answer, seconds_between_requests = request_with_registered_retries(
            query, seconds_between_requests
        )
    except EndpointNotSearched as not_searched:
        return (
            _not_searched(
                endpoint_id, endpoint_kind, query, f"journal query: {not_searched.reason}"
            ),
            not_searched.seconds_between_requests,
        )

    counted_journal_records = int(journal_answer["hitCount"])
    earliest_year = None
    results = journal_answer.get("resultList", {}).get("result", [])
    if results:
        first_publication_date = results[0].get("firstPublicationDate") or ""
        if len(first_publication_date) >= 4 and first_publication_date[:4].isdigit():
            earliest_year = int(first_publication_date[:4])

    # Preprints are counted separately because the project's preprint rule admits only the
    # recent, unpublished ones, which no single query can express.
    earliest_admitted_preprint_date = last_publication_date - timedelta(
        days=int(PREPRINT_RECENCY_MONTHS * 30.44)
    )
    preprint_query = (
        f"({named_group(query_terms, gene_annotation_symbol)})"
        f' AND SRC:"PPR"'
        f" AND (FIRST_PDATE:[{earliest_admitted_preprint_date.isoformat()}"
        f" TO {last_publication_date.isoformat()}])"
        f" AND NOT (HAS_PUBLISHED_VERSION:y)"
    )
    time.sleep(seconds_between_requests)
    try:
        preprint_answer, seconds_between_requests = request_with_registered_retries(
            preprint_query, seconds_between_requests
        )
    except EndpointNotSearched as not_searched:
        return (
            _not_searched(
                endpoint_id, endpoint_kind, query, f"preprint query: {not_searched.reason}"
            ),
            not_searched.seconds_between_requests,
        )
    counted_recent_preprints = int(preprint_answer["hitCount"])

    return (
        EndpointStudyVolume(
            endpoint_id=endpoint_id,
            endpoint_kind=endpoint_kind,
            counted_records=counted_journal_records + counted_recent_preprints,
            counted_journal_records=counted_journal_records,
            counted_recent_preprints=counted_recent_preprints,
            earliest_counted_publication_year=earliest_year,
            query_sent=query,
            not_searched_reason="",
        ),
        seconds_between_requests,
    )


def read_endpoint_table(path: str) -> list[tuple[str, str, list[str]]]:
    endpoints = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            endpoint_kind = row["endpoint_kind"].strip()
            if endpoint_kind not in VALID_ENDPOINT_KINDS:
                raise ValueError(
                    f"{row['endpoint_id']}: endpoint_kind {endpoint_kind!r} is not one of "
                    f"{VALID_ENDPOINT_KINDS}"
                )
            query_terms = [
                term.strip() for term in row["query_terms"].split("|") if term.strip()
            ]
            endpoints.append((row["endpoint_id"].strip(), endpoint_kind, query_terms))
    return endpoints


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoints", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument(
        "--last-publication-date",
        required=True,
        help="the fixed upper bound on a counted record's first publication date, so a "
        "count can be reproduced; the value registered as [P 20] once it is set",
    )
    parser.add_argument("--seconds-between-requests", type=float,
                        default=SECONDS_BETWEEN_REQUESTS_AT_START)
    parser.add_argument("--gene-annotation-field", action="store_true",
                        help="also match Europe PMC's gene annotation (GENE_PROTEIN) for a gene endpoint, by its "
                             "symbol, in both the journal and the preprint query. Off by default, so the counts of "
                             "20 December 2026 stay reproducible by this script; on, it is the query form of the "
                             "owner's ruling of 24 December 2026, which measures a gene partly by how well the "
                             "annotation covers it")
    arguments = parser.parse_args(argv)

    last_publication_date = date.fromisoformat(arguments.last_publication_date)
    endpoints = read_endpoint_table(arguments.endpoints)
    seconds_between_requests = arguments.seconds_between_requests

    # Resumable checkpoint: each completed endpoint's row is appended to <output>.partial.csv
    # as it finishes and reloaded on relaunch, so a container restart continues from where it
    # stopped instead of restarting from zero. The per-endpoint search is unchanged, and the
    # final output is written in endpoint-list order, so the output (and its hash) is identical
    # to an uninterrupted run; only the post-refusal pace, which doubles for the rest of a run,
    # resets across a restart, which affects timing and not the counts.
    field_names = [field.name for field in fields(EndpointStudyVolume)]
    partial_path = arguments.output + ".partial.csv"
    completed_row_by_endpoint: dict[str, dict] = {}
    if os.path.exists(partial_path):
        with open(partial_path, newline="", encoding="utf-8") as partial_handle:
            for completed_row in csv.DictReader(partial_handle):
                completed_row_by_endpoint[completed_row["endpoint_id"]] = completed_row
    partial_needs_header = (
        not os.path.exists(partial_path) or os.path.getsize(partial_path) == 0
    )
    partial_append_handle = open(partial_path, "a", newline="", encoding="utf-8")
    partial_writer = csv.DictWriter(partial_append_handle, fieldnames=field_names)
    if partial_needs_header:
        partial_writer.writeheader()
        partial_append_handle.flush()

    counted_rows: list[dict] = []
    for position, (endpoint_id, endpoint_kind, query_terms) in enumerate(endpoints):
        already_done = completed_row_by_endpoint.get(endpoint_id)
        if already_done is not None:
            counted_rows.append(already_done)
            print(
                f"[{position + 1}/{len(endpoints)}] {endpoint_id}: cached",
                file=sys.stderr,
            )
            continue
        volume, seconds_between_requests = count_records_for_endpoint(
            endpoint_id,
            endpoint_kind,
            query_terms,
            last_publication_date,
            seconds_between_requests,
            endpoint_id if arguments.gene_annotation_field and endpoint_kind == "gene" else None,
        )
        row = asdict(volume)
        counted_rows.append(row)
        partial_writer.writerow(row)
        partial_append_handle.flush()
        if volume.not_searched_reason:
            print(
                f"[{position + 1}/{len(endpoints)}] {endpoint_id}: "
                f"NOT SEARCHED ({volume.not_searched_reason})",
                file=sys.stderr,
            )
        else:
            print(
                f"[{position + 1}/{len(endpoints)}] {endpoint_id}: "
                f"{volume.counted_records} records",
                file=sys.stderr,
            )
        if position + 1 < len(endpoints):
            time.sleep(seconds_between_requests)
    partial_append_handle.close()

    with open(arguments.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=field_names)
        writer.writeheader()
        for row in counted_rows:
            writer.writerow(row)

    with open(arguments.output, "rb") as handle:
        output_sha256 = hashlib.sha256(handle.read()).hexdigest()
    endpoints_not_searched = [
        row["endpoint_id"] for row in counted_rows if row.get("not_searched_reason")
    ]
    print(
        json.dumps(
            {
                "endpoints_counted": len(counted_rows),
                "endpoints_not_searched": len(endpoints_not_searched),
                "not_searched_ids": endpoints_not_searched,
                "last_publication_date": last_publication_date.isoformat(),
                "output_sha256": output_sha256,
            },
            indent=1,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
