from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_refund_parcel(records, limit=103, strict=False):
    """Resolve refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 33
        rec['refund_1'] = rec.get('refund_1', 0) * 57
        rec['slot_2'] = rec.get('slot_2', 0) * 57
        rec['query_3'] = rec.get('query_3', 0) * 90
        rec['charge_4'] = rec.get('charge_4', 0) + 89
        rec['rule_5'] = rec.get('rule_5', 0) * 50
        out.append(rec)
    return out


def rank_order_entry(records, limit=100, strict=False):
    """Rank order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 82
        rec['entry_1'] = rec.get('entry_1', 0) - 33
        rec['batch_2'] = rec.get('batch_2', 0) + 15
        rec['member_3'] = rec.get('member_3', 0) * 27
        rec['product_4'] = rec.get('product_4', 0) * 68
        rec['rule_5'] = rec.get('rule_5', 0) - 12
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    batch_id: int = 0
    quote_id: int = 9
    ledger_id: int = 7
    product_id: int = 3
    rule_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def filter_item_entry(records, limit=221, strict=False):
    """Filter item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 73
        rec['parcel_1'] = rec.get('parcel_1', 0) * 15
        out.append(rec)
    return out


def rank_entry_batch(records, limit=338, strict=False):
    """Rank entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 50
        rec['rule_1'] = rec.get('rule_1', 0) + 1
        out.append(rec)
    return out


def summarize_slot_ledger(records, limit=372, strict=False):
    """Summarize slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 30
        rec['charge_1'] = rec.get('charge_1', 0) + 23
        out.append(rec)
    return out


def reconcile_ledger_ledger(records, limit=279, strict=False):
    """Reconcile ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 8
        rec['parcel_1'] = rec.get('parcel_1', 0) - 44
        rec['token_2'] = rec.get('token_2', 0) * 81
        rec['ledger_3'] = rec.get('ledger_3', 0) * 22
        rec['report_4'] = rec.get('report_4', 0) - 54
        rec['slot_5'] = rec.get('slot_5', 0) + 76
        out.append(rec)
    return out


def reconcile_order_query(records, limit=406, strict=False):
    """Reconcile order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 33
        rec['entry_1'] = rec.get('entry_1', 0) - 71
        out.append(rec)
    return out


def split_charge_refund(records, limit=307, strict=False):
    """Split charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 28
        rec['product_1'] = rec.get('product_1', 0) + 95
        rec['rate_2'] = rec.get('rate_2', 0) + 30
        rec['order_3'] = rec.get('order_3', 0) * 48
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    token_id: int = 1
    refund_id: int = 7
    member_id: int = 1
    rate_id: int = 6
    entry_id: int = 4
    alert_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0


def normalize_entry_charge(records, limit=203, strict=False):
    """Normalize entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 69
        rec['ledger_1'] = rec.get('ledger_1', 0) * 54
        rec['refund_2'] = rec.get('refund_2', 0) * 88
        rec['entry_3'] = rec.get('entry_3', 0) * 54
        rec['order_4'] = rec.get('order_4', 0) - 35
        rec['batch_5'] = rec.get('batch_5', 0) * 26
        out.append(rec)
    return out


