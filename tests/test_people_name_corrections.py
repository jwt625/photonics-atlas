"""Publisher name corrections must stay scoped and keep imported evidence intact."""

import pytest

from photonics_atlas import people as P


def test_ledentsov_correction_preserves_slots_and_raw_metadata() -> None:
    junior = P.Slot("ofc2026:M3H.2#4", "ofc2026", "ofc2026:M3H.2", 4, ["Nikolay Ledentsov"])
    senior = P.Slot("ofc2026:M3H.2#6", "ofc2026", "ofc2026:M3H.2", 6, ["Nikolay Ledentsov"])
    other = P.Slot("ofc2026:OTHER#4", "ofc2026", "ofc2026:OTHER", 4, ["Nikolay Ledentsov"])
    junior.affs = [P.Aff(1, "VI Systems GmbH", [], "", "DE", "", "authors_json#4")]
    P.apply_name_corrections([junior, senior, other])
    P.apply_name_corrections([junior, senior, other])  # idempotent
    assert junior.names == ["Nikolay Ledentsov Jr.", "Nikolay Ledentsov"]
    assert P.display_name([junior]) == "Nikolay Ledentsov Jr."
    assert senior.names == other.names == ["Nikolay Ledentsov"]
    assert junior.affs[0].printed_name == "Nikolay Ledentsov"
    assert junior.affs[0].locator == "authors_json#4"
    assert junior.orcid == senior.orcid == ""


def test_name_correction_rejects_changed_upstream_author() -> None:
    slot = P.Slot("ofc2026:M3H.2#4", "ofc2026", "ofc2026:M3H.2", 4, ["Different Author"])
    with pytest.raises(ValueError, match="stale name correction"):
        P.apply_name_corrections([slot])
