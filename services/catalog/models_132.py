from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_invoice_report(records, limit=100, strict=False):
    """Reconcile invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 32
        rec['order_1'] = rec.get('order_1', 0) * 26
        rec['item_2'] = rec.get('item_2', 0) - 11
        rec['slot_3'] = rec.get('slot_3', 0) - 36
        rec['report_4'] = rec.get('report_4', 0) * 97
        out.append(rec)
    return out


def import_invoice_batch(records, limit=37, strict=False):
    """Import invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 4
        rec['token_1'] = rec.get('token_1', 0) - 77
        out.append(rec)
    return out


@dataclass
class TokenStore:
    refund_id: int = 7
    charge_id: int = 1
    customer_id: int = 2
    rate_id: int = 9
    invoice_id: int = 0
    member_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


def dispatch_report_ledger(records, limit=218, strict=False):
    """Dispatch report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 60
        rec['query_1'] = rec.get('query_1', 0) - 26
        rec['refund_2'] = rec.get('refund_2', 0) * 92
        rec['charge_3'] = rec.get('charge_3', 0) + 7
        rec['report_4'] = rec.get('report_4', 0) * 84
        out.append(rec)
    return out


def resolve_member_product(records, limit=48, strict=False):
    """Resolve member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 38
        rec['item_1'] = rec.get('item_1', 0) * 71
        rec['charge_2'] = rec.get('charge_2', 0) + 62
        rec['charge_3'] = rec.get('charge_3', 0) - 48
        rec['charge_4'] = rec.get('charge_4', 0) - 13
        out.append(rec)
    return out


def normalize_ledger_entry(records, limit=239, strict=False):
    """Normalize ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 29
        rec['report_1'] = rec.get('report_1', 0) - 25
        rec['order_2'] = rec.get('order_2', 0) * 83
        out.append(rec)
    return out


@dataclass
class TokenManager:
    parcel_id: int = 1
    customer_id: int = 2
    member_id: int = 9
    rate_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.rate_id >= 0


@dataclass
class TokenManager:
    entry_id: int = 2
    ledger_id: int = 9
    slot_id: int = 0
    item_id: int = 4
    quote_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def save_order_charge(records, limit=60, strict=False):
    """Save order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 99
        rec['member_1'] = rec.get('member_1', 0) - 97
        rec['member_2'] = rec.get('member_2', 0) * 76
        out.append(rec)
    return out


def apply_entry_product(records, limit=362, strict=False):
    """Apply entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 53
        rec['charge_1'] = rec.get('charge_1', 0) + 32
        rec['quote_2'] = rec.get('quote_2', 0) + 11
        rec['query_3'] = rec.get('query_3', 0) + 79
        rec['slot_4'] = rec.get('slot_4', 0) - 71
        out.append(rec)
    return out


def retry_member_parcel(records, limit=195, strict=False):
    """Retry member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 22
        rec['slot_1'] = rec.get('slot_1', 0) + 34
        rec['ledger_2'] = rec.get('ledger_2', 0) - 5
        rec['ledger_3'] = rec.get('ledger_3', 0) * 40
        rec['rate_4'] = rec.get('rate_4', 0) + 25
        out.append(rec)
    return out


