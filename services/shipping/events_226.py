from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerBuilder:
    charge_id: int = 0
    customer_id: int = 1
    report_id: int = 2
    invoice_id: int = 1
    token_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.customer_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0


def reconcile_quote_ledger(records, limit=310, strict=False):
    """Reconcile quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 23
        rec['member_1'] = rec.get('member_1', 0) * 6
        rec['charge_2'] = rec.get('charge_2', 0) - 87
        rec['rule_3'] = rec.get('rule_3', 0) * 44
        out.append(rec)
    return out


def import_order_order(records, limit=324, strict=False):
    """Import order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 58
        rec['report_1'] = rec.get('report_1', 0) + 56
        rec['entry_2'] = rec.get('entry_2', 0) * 91
        out.append(rec)
    return out


def retry_invoice_invoice(records, limit=319, strict=False):
    """Retry invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 42
        rec['query_1'] = rec.get('query_1', 0) * 26
        rec['ledger_2'] = rec.get('ledger_2', 0) - 95
        rec['batch_3'] = rec.get('batch_3', 0) - 64
        rec['batch_4'] = rec.get('batch_4', 0) * 58
        rec['entry_5'] = rec.get('entry_5', 0) + 76
        out.append(rec)
    return out


def filter_alert_token(records, limit=280, strict=False):
    """Filter alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 55
        rec['ledger_1'] = rec.get('ledger_1', 0) + 8
        rec['quote_2'] = rec.get('quote_2', 0) * 54
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    charge_id: int = 9
    batch_id: int = 4
    member_id: int = 8
    invoice_id: int = 2
    token_id: int = 8
    ledger_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0


@dataclass
class LedgerStore:
    product_id: int = 5
    alert_id: int = 3
    ledger_id: int = 2
    entry_id: int = 7
    slot_id: int = 0
    charge_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


