"""Read-only Bohrium paper and LKM v2 retrieval. Python 3.10+, standard library only."""

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://open.bohrium.com/openapi/v2/lkm"
PAPER_URL = "https://open.bohrium.com/openapi/v2/paper/rag/pass/keyword"
VERSION = "1.2"
SCOPES = ("abstract", "claim", "premise", "conclusion", "question", "problem",
          "open_question", "subproblem", "reasoning_chain")


class LKMError(Exception):
    def __init__(self, message, response=None):
        super().__init__(message)
        self.response = response


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise LKMError("Redirect refused; verify the official API endpoint.")


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="operation", required=True)
    for name in ("papers", "search", "reasoning", "graph", "references", "claim", "nodes"):
        q = sub.add_parser(name)
        q.add_argument("--out", required=True, type=Path)
        q.add_argument("--dry-run", action="store_true")
        q.add_argument("--timeout", type=float, default=30)
        if name in ("papers", "search", "reasoning"):
            q.add_argument("--query", required=True)
            q.add_argument("--keyword", action="append", default=[], required=name == "papers",
                           help="Required for papers; repeat for multiple keywords.")
            q.add_argument("--limit", type=int, default=20)
            q.add_argument("--from-date")
            q.add_argument("--to-date")
            if name == "papers":
                q.add_argument("--search-type", type=int, choices=(0, 1), default=1)
                q.add_argument("--jcr-zone", action="append", choices=("Q1", "Q2", "Q3", "Q4"), default=[])
                q.add_argument("--database", action="append", default=[])
                q.add_argument("--area-id", action="append", default=[])
                q.add_argument("--publication-id", action="append", type=int, default=[])
                q.add_argument("--subject-id", action="append", type=int, default=[])
            else:
                q.add_argument("--offset", type=int, default=0)
                q.add_argument("--mode", choices=("hybrid", "semantic", "lexical"), default="hybrid")
                q.add_argument("--sort", choices=("relevance", "recent", "comprehensive", "journal"), default="relevance")
                q.add_argument("--paper-id", action="append", default=[])
                q.add_argument("--doi", action="append", default=[])
                q.add_argument("--title")
                if name == "search":
                    q.add_argument("--scope", action="append", choices=SCOPES, default=[])
                    q.add_argument("--role", choices=("conclusion", "premise", "highlight"))
        elif name == "graph":
            g = q.add_mutually_exclusive_group(required=True)
            for flag in ("doi", "paper-id", "package-id", "title"):
                g.add_argument("--" + flag)
        elif name == "references":
            q.add_argument("--doi", action="append", default=[])
            q.add_argument("--paper-id", action="append", default=[])
        elif name == "claim":
            q.add_argument("--id", required=True)
            q.add_argument("--max-chains", type=int, default=10)
        else:
            q.add_argument("--id", required=True, action="append")
    return p


def require(condition, message):
    if not condition:
        raise ValueError(message)


def clean(value):
    require(isinstance(value, str) and bool(value.strip()), "An identifier/query must not be empty.")
    return value.strip()


def node_id(value):
    value = clean(value)
    require(re.fullmatch(r"gcn_[A-Za-z0-9_-]+", value) is not None,
            "Use a returned global gcn_ ID, not a paper ID or local graph ID.")
    return value


def paper_id(value):
    value = clean(value)
    require(re.fullmatch(r"[0-9]+", value) is not None, "paper-id must be digits without the paper: prefix.")
    return value


def date_bounds(args):
    start, end = args.from_date, args.to_date
    for value in (start, end):
        if value is not None:
            require(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is not None,
                    "Dates must use YYYY-MM-DD.")
            dt.date.fromisoformat(value)
    require(not (start and end) or start <= end, "from-date must not exceed to-date.")
    return start, end


def build_request(args):
    require(0 < args.timeout <= 60, "timeout must be between 0 and 60 seconds.")
    op = args.operation
    method = "POST"
    path = "/" + op
    if op in ("papers", "search", "reasoning"):
        require(1 <= args.limit <= 100, "limit must be 1..100.")
        require(len(args.keyword) <= 10, "At most 10 keywords are allowed.")
        keywords = [clean(k) for k in args.keyword]
        require(all(len(k) <= 100 for k in keywords), "Each keyword must have at most 100 characters.")
        start, end = date_bounds(args)
        if op == "papers":
            require(bool(keywords), "papers requires at least one --keyword.")
            require(all(v > 0 for v in args.publication_id + args.subject_id), "Journal/subject IDs must be positive integers returned by Bohrium, not invented IDs.")
            body = {"words": keywords, "question": clean(args.query), "type": args.search_type,
                    "startTime": start or "", "endTime": end or "", "pageSize": args.limit}
            for key, values in (("jcrZones", args.jcr_zone), ("includeDbs", args.database),
                                ("areaIds", args.area_id), ("publicationIds", args.publication_id),
                                ("subjectIds", args.subject_id)):
                if values:
                    body[key] = list(dict.fromkeys(clean(v) if isinstance(v, str) else v for v in values))
            return method, PAPER_URL, body
        require(0 <= args.offset <= 10000, "offset must be 0..10000.")
        require(len(args.paper_id) <= 50 and len(args.doi) <= 50, "At most 50 paper IDs and 50 DOIs are allowed per query.")
        filters = {"limit_publication_date": bool(start or end)}
        for key, value in (("publication_date_start", start), ("publication_date_end", end),
                           ("title", clean(args.title) if args.title is not None else None),
                           ("paper_ids", [paper_id(v) for v in args.paper_id]),
                           ("dois", [clean(v) for v in args.doi])):
            if value:
                filters[key] = value
        if op == "search" and args.role:
            filters["role"] = args.role
        body = {"query": clean(args.query), "keywords": keywords,
                "retrieval_mode": args.mode, "sort_by": args.sort,
                "filters": filters,
                "offset": args.offset, "limit": args.limit}
        if op == "search" and args.scope:
            body["scopes"] = list(dict.fromkeys(args.scope))
        if op == "reasoning":
            path = "/reasoning/search"
            body["format"] = "graph"
    elif op == "graph":
        path = "/papers/graph"
        body = {k: clean(getattr(args, k)) for k in ("doi", "paper_id", "package_id", "title")
                if getattr(args, k) is not None}
        if "paper_id" in body:
            body["paper_id"] = paper_id(body["paper_id"])
        if "package_id" in body:
            require(re.fullmatch(r"paper:[0-9]+", body["package_id"]) is not None,
                    "package-id must have the form paper:<digits>.")
    elif op == "references":
        path = "/papers/reference"
        require(1 <= len(args.doi) + len(args.paper_id) <= 20,
                "references requires 1..20 combined DOI/paper identifiers.")
        body = {"dois": [clean(v) for v in args.doi],
                "paper_ids": [paper_id(v) for v in args.paper_id],
                "with_abstract": True, "with_reference": True, "with_cited_by": True}
    elif op == "claim":
        require(1 <= args.max_chains <= 100, "max-chains must be 1..100.")
        path = "/claims/" + node_id(args.id) + "/reasoning?" + urllib.parse.urlencode(
            {"format": "graph", "max_chains": args.max_chains})
        method, body = "GET", None
    elif op == "nodes":
        require(1 <= len(args.id) <= 100, "nodes requires 1..100 IDs.")
        path = "/variables/batch"
        body = {"ids": list(dict.fromkeys(node_id(v) for v in args.id))}
    else:
        raise ValueError("Unsupported operation.")
    return method, BASE + path, body


def fetch(method, url, body, key, timeout, opener=None):
    require(bool(key and key.strip()), "BOHR_ACCESS_KEY is not configured.")
    encoded = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(url, data=encoded, method=method, headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json",
        "Accept": "application/json", "User-Agent": "Open-Research-Referee/" + VERSION})
    opener = opener or urllib.request.build_opener(NoRedirect())
    try:
        with opener.open(request, timeout=timeout) as response:
            if not 200 <= response.status < 300:
                raise LKMError("HTTP request failed with status " + str(response.status))
            payload = response.read().decode("utf-8")
            try:
                result = json.loads(payload)
                envelopes = [result]
            except ValueError:
                if url != PAPER_URL:
                    raise
                envelopes = [json.loads(line) for line in payload.splitlines() if line.strip()]
                require(bool(envelopes), "Empty response.")
                result = envelopes[0]
    except urllib.error.HTTPError as exc:
        raise LKMError("HTTP request failed with status " + str(exc.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise LKMError("Network/TLS failure or timeout; no successful retrieval recorded.") from None
    except (ValueError, UnicodeError):
        raise LKMError("Response is not valid UTF-8 JSON.") from None
    for envelope in envelopes:
        if not isinstance(envelope, dict) or type(envelope.get("code")) is not int:
            raise LKMError("Response lacks an integer business status code.")
        if envelope["code"] != 0:
            error = envelope.get("error", {})
            detail = error.get("msg", "") if isinstance(error, dict) else ""
            message = "Bohrium business error code " + str(envelope["code"])
            if detail:
                message += ": " + str(detail)[:500]
            # Preserve metadata on partial failures, without treating the failed
            # graph operation as successful or caching it as an empty search.
            raise LKMError(message.replace(key, "[REDACTED]"), response=envelope)
        expected = list if url == PAPER_URL else dict
        if not isinstance(envelope.get("data"), expected):
            raise LKMError("Successful envelope lacks the expected data container.")
    if len(envelopes) > 1:
        # Keep the documented first response and preserve all additional records.
        result = dict(result, additional_envelopes=envelopes[1:])
    return result


def write_record(path, record, key=""):
    rendered = json.dumps(record, ensure_ascii=False, indent=2)
    if key:
        rendered = rendered.replace(key, "[REDACTED]")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(rendered + "\n")


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        require(not args.out.exists(), "Output already exists; choose a new evidence filename.")
        method, url, body = build_request(args)
        record = {"adapter_version": VERSION, "provider": "bohrium-paper-search" if args.operation == "papers" else "bohrium-lkm",
                  "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
                  "request": {"method": method, "url": url, "body": body},
                  "status": "not_run"}
        key = "" if args.dry_run else os.environ.get("BOHR_ACCESS_KEY", "")
        exit_code = 0
        if not args.dry_run:
            try:
                record["response"] = fetch(method, url, body, key, args.timeout)
                record["status"] = "success"
            except (LKMError, ValueError) as exc:
                record.update(status="error", error=str(exc))
                if getattr(exc, "response", None) is not None:
                    record["response"] = exc.response
                exit_code = 2
        write_record(args.out, record, key)
        print(json.dumps({"status": record["status"], "artifact": str(args.out)}, ensure_ascii=False))
        return exit_code
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
