def render_receipt(passed: int, expected: int, evidence: tuple[str, ...]) -> str:
    """Format a synthetic review receipt for a human reader."""
    sources = tuple(source for source in evidence if source.strip())
    ready = expected > 0 and passed == expected and bool(sources)
    status = "Ready for human review" if ready else "Needs evidence"
    return "\n".join(("Review receipt", f"Status: {status}", f"Checks: {passed}/{expected}", *sources))
