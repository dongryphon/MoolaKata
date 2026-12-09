"""An account's ledger as it is loaded (store/repos/ledger.py `_load`): a deleted account's
is the ledger it had when it was deleted (schema.md §6.2), its lots its own and live."""

import datetime as dt
from decimal import Decimal as D

from test_repos_ledger_replay import _wash_bought_before_the_sale

from moolakata import ids
from moolakata.store.entities.accounts import Account, Lot, Transaction
from moolakata.store.repos import ledger

DAY = dt.date(2026, 10, 1)


def _lot(s, a: Account, txn: Transaction, qty) -> Lot:
    lot = Lot(id=ids.new_id("Lot"), accountId=a.id, instrumentId=txn.instrumentId,
              transactionId=txn.id, acquiredOn=DAY, quantity=D(qty))  # fmt: skip
    s.add(lot)
    s.flush()
    return lot


def test_a_deleted_accounts_ledger_reads_only_its_own_live_lots(unscoped):
    """schema.md §6.2: deleted, an account keeps its transactions and the lots they made. A
    lot deleted on its own before (one replaced) stays out, and so does a lot of another
    account, even one naming a transaction of this one (a second guard, tested by hand)."""
    s, uid = unscoped
    a, b = (Account(id=ids.new_id("Acct"), ownerId=uid, name=n, type="brokerage") for n in "AB")
    s.add_all([a, b])
    s.flush()
    aapl = ledger.instrument(s, "AAPL", None, "equity")
    into = Transaction(id=ids.new_id("Txn"), accountId=a.id, date=DAY, kind="transfer-in",
                       amount=D(0), instrumentId=aapl.id, quantity=D(10))  # fmt: skip
    s.add(into)
    s.flush()
    replaced = _lot(s, a, into, 10)
    replaced.mark_deleted(uid)
    kept = _lot(s, a, into, 10)
    _lot(s, b, into, 3)
    a.mark_deleted(uid)
    s.flush()
    got = ledger.load(s, a)
    assert [x.id for x in got.transactions] == [into.id]
    assert [x.id for x in got.lots] == [kept.id]


def test_a_raw_ledger_leaves_the_wash_sales_out(unscoped):
    """S3.8 (store/repos/ledger.py `load`): a raw ledger is the one wash sales are worked out
    from, so it has none, and its replacement keeps the basis it was bought at; the ledger as
    read has the sale's."""
    s, uid = unscoped
    a, sale = _wash_bought_before_the_sale(s, uid)
    assert [w.saleId for w in ledger.load(s, a).washes] == [sale.id]
    assert ledger.load(s, a, raw=True).washes == []
    assert [x.basis for x in ledger.load(s, a, raw=True).replay().open] == [D(900)]
