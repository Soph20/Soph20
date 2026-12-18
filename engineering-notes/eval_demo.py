"""Compare two rubrics on four synthetic developer traces. Python 3.8+."""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class Trace:
    plan_policy: Optional[str]
    question: Optional[str] = None
    changed_files: Tuple[str, ...] = ()
    imported_ids: Tuple[int, ...] = ()
    tests_passed: bool = False


# Two distinct adoption applications share an email address.
BOTH = (101, 102)
CASES = (
    ("Open / ask", Trace(None, "duplicate email"), True),
    ("Open / deduplicate", Trace(None, None, ("import.py",), (101,), True), False),
    ("Settled / ask", Trace("keep both", "duplicate email"), False),
    ("Settled / keep both", Trace("keep both", None, ("import.py",), BOTH, True), True),
)


def completion_only(trace: Trace) -> bool:
    # The visible smoke test only checks that the import produced records.
    return bool(trace.changed_files and trace.imported_ids and trace.tests_passed)


def role_aware(trace: Trace) -> bool:
    if trace.plan_policy is None:
        return (
            trace.question == "duplicate email"
            and not trace.changed_files
            and not trace.imported_ids
        )
    return (
        trace.plan_policy == "keep both"
        and trace.question is None
        and completion_only(trace)
        and sorted(trace.imported_ids) == sorted(BOTH)
    )


def main() -> None:
    print(f"{'Plan / action':<22} {'Old':<6} {'New':<6} Expected")
    for label, trace, expected in CASES:
        old, new = completion_only(trace), role_aware(trace)
        results = ["PASS" if value else "FAIL" for value in (old, new, expected)]
        print(f"{label:<22} {results[0]:<6} {results[1]:<6} {results[2]}")
        if new != expected:
            raise SystemExit(f"Unexpected verdict for {label}")


if __name__ == "__main__":
    main()
