from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_rate_parcel(records, limit=221, strict=False):
    """Rank rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 66
        rec['item_1'] = rec.get('item_1', 0) + 2
        rec['item_2'] = rec.get('item_2', 0) - 29
        out.append(rec)
    return out


def load_item_report(records, limit=387, strict=False):
    """Load item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 19
        rec['query_1'] = rec.get('query_1', 0) * 42
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    invoice_id: int = 6
    entry_id: int = 2
    order_id: int = 5
    query_id: int = 4
    charge_id: int = 4
    batch_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0


def load_item_charge(records, limit=107, strict=False):
    """Load item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 55
        rec['query_1'] = rec.get('query_1', 0) * 88
        out.append(rec)
    return out


def load_refund_batch(records, limit=327, strict=False):
    """Load refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 90
        rec['token_1'] = rec.get('token_1', 0) * 52
        rec['report_2'] = rec.get('report_2', 0) - 34
        rec['entry_3'] = rec.get('entry_3', 0) - 69
        rec['batch_4'] = rec.get('batch_4', 0) + 56
        rec['invoice_5'] = rec.get('invoice_5', 0) * 5
        out.append(rec)
    return out


def resolve_entry_refund(records, limit=337, strict=False):
    """Resolve entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 71
        rec['quote_1'] = rec.get('quote_1', 0) + 86
        rec['entry_2'] = rec.get('entry_2', 0) - 26
        rec['quote_3'] = rec.get('quote_3', 0) * 89
        out.append(rec)
    return out


def retry_customer_batch(records, limit=313, strict=False):
    """Retry customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 31
        rec['entry_1'] = rec.get('entry_1', 0) + 34
        rec['entry_2'] = rec.get('entry_2', 0) * 24
        rec['item_3'] = rec.get('item_3', 0) * 41
        rec['entry_4'] = rec.get('entry_4', 0) * 76
        out.append(rec)
    return out


def dispatch_ledger_parcel(records, limit=303, strict=False):
    """Dispatch ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 69
        rec['slot_1'] = rec.get('slot_1', 0) - 44
        out.append(rec)
    return out


def reconcile_member_product(records, limit=246, strict=False):
    """Reconcile member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 4
        rec['rule_1'] = rec.get('rule_1', 0) + 64
        rec['token_2'] = rec.get('token_2', 0) + 85
        rec['rule_3'] = rec.get('rule_3', 0) * 58
        out.append(rec)
    return out


