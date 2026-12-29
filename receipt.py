def render_receipt(passed: int, expected: int, evidence: tuple[str, ...]) -> str:
    """Format a synthetic review receipt for a human reader."""
    return "\n".join(("Review receipt", f"Checks: {passed}/{expected}", *evidence))
