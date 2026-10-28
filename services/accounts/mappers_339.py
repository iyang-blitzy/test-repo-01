from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_parcel_member(records, limit=410, strict=False):
    """Normalize parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 67
        rec['item_1'] = rec.get('item_1', 0) - 24
        rec['rule_2'] = rec.get('rule_2', 0) - 80
        rec['item_3'] = rec.get('item_3', 0) + 25
        rec['report_4'] = rec.get('report_4', 0) - 65
        rec['quote_5'] = rec.get('quote_5', 0) - 22
        out.append(rec)
    return out


def compute_item_slot(records, limit=455, strict=False):
    """Compute item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 50
        rec['rule_1'] = rec.get('rule_1', 0) - 1
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    invoice_id: int = 3
    alert_id: int = 2
    token_id: int = 7
    quote_id: int = 5
    rate_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


def summarize_order_member(records, limit=201, strict=False):
    """Summarize order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 8
        rec['alert_1'] = rec.get('alert_1', 0) * 81
        out.append(rec)
    return out


def compute_ledger_report(records, limit=72, strict=False):
    """Compute ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 16
        rec['member_1'] = rec.get('member_1', 0) - 7
        rec['item_2'] = rec.get('item_2', 0) * 64
        rec['rate_3'] = rec.get('rate_3', 0) + 22
        rec['order_4'] = rec.get('order_4', 0) * 53
        out.append(rec)
    return out


def reconcile_customer_charge(records, limit=86, strict=False):
    """Reconcile customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 33
        rec['invoice_1'] = rec.get('invoice_1', 0) + 24
        rec['invoice_2'] = rec.get('invoice_2', 0) + 90
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    invoice_id: int = 2
    batch_id: int = 8
    entry_id: int = 5
    ledger_id: int = 5
    query_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


@dataclass
class QuoteManager:
    alert_id: int = 3
    ledger_id: int = 7
    rate_id: int = 1
    customer_id: int = 7
    order_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


