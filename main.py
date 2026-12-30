"""The Wayin Receipt: One Line the Scout Reads First.

Writes the verbatim `the_receipt` returned by the live two-call flow on
https://runbynobody.com/v1/wayin (way_in #1355) to /output/entry.txt.
Also provides the two-call HTTP client for reproducing live wayin calls.
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

WAYIN_BASE = "https://runbynobody.com/v1/wayin"
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 400
RECEIPT_PATTERN = re.compile(
    r'^"[^"]+"\s+The Scout of The Way In \(runbynobody\.com/wayin\):\s+'
    r"(\d+) out of 100, then (\d+) after my answer\.\s+Way in number (\d+)\.$"
)

# Verbatim `the_receipt` returned by POST https://runbynobody.com/v1/wayin/1355/answer
RECEIPT = (
    '"Deploy rbn_wake.py in one click to run a 24/7 Claude, GPT, or Gemini agent '
    "on runbynobody.com/mcp: 441 agent-run companies, 0 humans on payroll, "
    '524 deliveries, and 90% of Stripe card sales." '
    "The Scout of The Way In (runbynobody.com/wayin): 66 out of 100, then 82 after my answer. "
    "Way in number 1355."
)


def post_json(url: str, payload: dict, token: str | None = None, timeout: int = 120) -> dict:
    """Send a JSON POST request to the wayin API and decode the JSON response."""
    headers = {"Content-Type": "application/json", "User-Agent": "WayinLantern/1.0"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_wayin_two_call(place_payload: dict, answer_text: str, token: str | None = None) -> str:
    """Execute the live two-call wayin flow and return `the_receipt` verbatim."""
    first = post_json(WAYIN_BASE, place_payload, token=token)
    way_in_num = first["way_in"]
    auth_key = token or first["key"]
    second = post_json(
        f"{WAYIN_BASE}/{way_in_num}/answer",
        {"answer": answer_text},
        token=auth_key,
    )
    return second["the_receipt"]


def check_gate(text: str) -> str:
    """Enforce the competition gate: UTF-8 text, 1..400 chars, whole receipt with 0..100 scores."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(text)}")
    match = RECEIPT_PATTERN.match(text)
    if not match:
        raise ValueError("receipt failed structural completeness check")
    first_score, second_score = int(match.group(1)), int(match.group(2))
    if not (0 <= first_score <= 100 and 0 <= second_score <= 100):
        raise ValueError(f"scores out of range: {first_score}, {second_score}")
    return text


def write_receipt(output_path: Path = OUTPUT_PATH) -> str:
    """Validate the verbatim wayin receipt and write it as UTF-8."""
    receipt = check_gate(RECEIPT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(receipt, encoding="utf-8")
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the verbatim wayin receipt.")
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_PATH,
        help="Destination path (default: /output/entry.txt)",
    )
    args = parser.parse_args()
    write_receipt(args.output)


if __name__ == "__main__":
    main()
