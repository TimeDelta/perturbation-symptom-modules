"""Send one JSON query to KRAKEN's documented REST service and save the question beside the answer.

The query script of `docs/records/2026-12/kraken_source_overlap_2026-12-26.md`. `experiments/read_public_page.py` reads
an address with a GET, and the questions the recheck of that record had to put to the service (which canonical node an identifier
resolves to, which edges join two nodes and under which provenance) are POST endpoints of the service's documented
API (kestrel.krakenkg.com/api/docs). This script is that reader's counterpart for a POST, and it holds the same limits
by using that reader's own code for them rather than restating them:

  1. the host's robots file is read first, through `PublicPageReader`, and a path it disallows is not queried;
  2. an answer of 401, 403 or 407, or one that carries a check that the visitor is human, is reported as a refusal;
     429, 500 and 503 are transient and the same query is sent again to the same host after a wait (CLAUDE.md, "429,
     503 and 500 are not refusals; the request is retried"), never through another host;
  3. a query that carries an e-mail address is not sent, and nothing of the owner's goes into a query: the bodies
     hold public identifiers (CURIEs) and nothing else;
  4. every answer is saved with its address, the query sent, the time and the SHA-256 of both, in a directory that
     holds nothing else, named as the reader names a page (the first 16 characters of the answer's SHA-256).

The service is paced as the reader paces a host (`SECONDS_BETWEEN_REQUESTS_TO_ONE_HOST`). It states no rate of its own
in its documentation as read on 26 December 2026, so the reader's pause is the margin.

  PYTHONPATH=. python docs/records/2026-12/kraken_source_overlap_2026-12-26/query_service.py --endpoint /canonicalize --query-file query.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from experiments.read_public_page import (
    CHALLENGE_STATUS_CODES,
    OPENER_THAT_DOES_NOT_FOLLOW_REDIRECTS,
    REQUEST_TIMEOUT_SECONDS,
    TRANSIENT_STATUS_CODES,
    USER_AGENT,
    PublicPageReader,
    looks_like_challenge,
)

SERVICE_ROOT = "https://kestrel.krakenkg.com/api"
DEFAULT_OUTPUT_DIRECTORY = Path("data/raw/kraken_api_2026-12-26")
SECONDS_TO_WAIT_AFTER_A_TRANSIENT_ANSWER = (20, 60, 120)
EMAIL_ADDRESS = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def post_json(address: str, query_bytes: bytes) -> tuple[int, str, bytes]:
    """Status code, content type and body of one POST of a JSON body. An HTTP error status is returned, not raised;
    a redirect is not followed and is returned as its status, so that a query is never re-sent to another address."""
    request = urllib.request.Request(
        address,
        data=query_bytes,
        method="POST",
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/json", "Accept": "application/json"},
    )
    try:
        with OPENER_THAT_DOES_NOT_FOLLOW_REDIRECTS.open(request, timeout=REQUEST_TIMEOUT_SECONDS * 3) as response:
            return response.status, response.headers.get("Content-Type", ""), response.read()
    except urllib.error.HTTPError as error:
        try:
            return error.code, error.headers.get("Content-Type", "") if error.headers else "", error.read() or b""
        finally:
            error.close()


def send_query(endpoint: str, query: dict, output_directory: Path, reader: PublicPageReader | None = None) -> dict:
    """Send one query and save it with its answer. Returns the record written beside the answer, or the record of why
    nothing was sent or saved."""
    address = SERVICE_ROOT + endpoint
    query_bytes = json.dumps(query, sort_keys=True, separators=(",", ":")).encode("utf-8")
    record: dict = {
        "address": address,
        "method": "POST",
        "requested_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "query_sha256": hashlib.sha256(query_bytes).hexdigest(),
    }
    if EMAIL_ADDRESS.search(query_bytes.decode("utf-8")):
        return record | {"read": False, "reason": "the query carries an e-mail address, so it is not sent"}

    reader = reader or PublicPageReader(output_directory)
    reason_not_allowed, robots_note = reader._robots_answer(address)  # the reader's own robots rule, not a copy of it
    if robots_note:
        record["robots_file"] = robots_note
    if reason_not_allowed:
        return record | {"read": False, "reason": reason_not_allowed}

    host = urllib.parse.urlsplit(address).hostname or ""
    for seconds_to_wait in (0, *SECONDS_TO_WAIT_AFTER_A_TRANSIENT_ANSWER):
        if seconds_to_wait:
            time.sleep(seconds_to_wait)
        reader._wait_for_host(host)
        status_code, content_type, body = post_json(address, query_bytes)
        record |= {"status_code": status_code, "content_type": content_type, "bytes": len(body)}
        if status_code not in TRANSIENT_STATUS_CODES:
            break
    else:
        return record | {"read": False, "transient": True,
                         "reason": f"the service stayed busy or unavailable (HTTP {status_code}) after every wait; "
                                   "the same query is to be sent to the same host again later"}

    answer_text = body.decode("utf-8", errors="replace")
    if status_code in CHALLENGE_STATUS_CODES or looks_like_challenge(status_code, answer_text):
        return record | {"read": False, "reason": f"refused (HTTP {status_code}); the refusal is respected"}
    if status_code != 200:
        return record | {"read": False, "reason": f"HTTP {status_code}: {answer_text[:300]}"}

    digest = hashlib.sha256(body).hexdigest()
    output_directory.mkdir(parents=True, exist_ok=True)
    saved_path = output_directory / f"{digest[:16]}.txt"
    saved_path.write_bytes(body)
    query_path = output_directory / f"{digest[:16]}.query.json"
    query_path.write_bytes(query_bytes)
    record |= {"read": True, "sha256": digest, "saved_as": str(saved_path), "query_saved_as": str(query_path)}
    saved_path.with_suffix(saved_path.suffix + ".json").write_text(json.dumps(record, indent=1))
    return record


def main() -> int:
    argument_parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    argument_parser.add_argument("--endpoint", required=True, help="a POST path of the service, such as /canonicalize")
    argument_parser.add_argument("--query-file", type=Path, required=True, help="a file holding the JSON body to send")
    argument_parser.add_argument("--output-directory", type=Path, default=DEFAULT_OUTPUT_DIRECTORY)
    arguments = argument_parser.parse_args()
    record = send_query(arguments.endpoint, json.loads(arguments.query_file.read_text()), arguments.output_directory)
    print(json.dumps(record))
    return 0 if record.get("read") else 1


if __name__ == "__main__":
    raise SystemExit(main())
