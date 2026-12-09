"""Finding or making an instrument (store/repos/ledger.py `instrument`, S2.1): one known by its
CUSIP is found by it, whatever symbol a file gives, and a deleted one is never found."""

from moolakata import ids
from moolakata.store.entities.accounts import Instrument
from moolakata.store.repos import ledger

CUSIP = "30303M102"


def _count(s) -> int:
    return s.query(Instrument).count()


def test_an_instrument_known_by_its_cusip_is_found_by_it_whatever_the_symbol(unscoped):
    """S2.1: a CUSIP names one security; a file naming it by another symbol (one since
    changed) or by none finds the instrument known by it, and makes no other."""
    s, _ = unscoped
    meta = Instrument(id=ids.new_id("Instr"), symbol="META", instrumentClass="equity",
                      cusip=CUSIP)  # fmt: skip
    s.add(meta)
    s.flush()
    before = _count(s)
    assert ledger.instrument(s, "FB", "Facebook", "equity", CUSIP) is meta
    assert ledger.instrument(s, None, None, "equity", CUSIP) is meta
    assert _count(s) == before
    # What it lacked, the file gives; its symbol stays.
    assert (meta.symbol, meta.name) == ("META", "Facebook")


def test_a_deleted_instrument_is_not_found_by_its_cusip(unscoped):
    """S2.1: a deleted instrument is gone: its CUSIP finds a new one, made under the symbol
    the file gives."""
    s, _ = unscoped
    old = Instrument(id=ids.new_id("Instr"), symbol="OLD", instrumentClass="equity",
                     cusip=CUSIP)  # fmt: skip
    s.add(old)
    s.flush()
    old.mark_deleted(None)
    s.flush()
    made = ledger.instrument(s, "NEW", "New Co", "equity", CUSIP)
    assert made is not old and not made.deleted
    assert (made.symbol, made.name, made.instrumentClass, made.cusip) == (
        "NEW",
        "New Co",
        "equity",
        CUSIP,
    )
