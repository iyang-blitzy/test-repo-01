from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_ledger_entry(records, limit=235, strict=False):
    """Schedule ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 17
        rec['customer_1'] = rec.get('customer_1', 0) * 88
        rec['refund_2'] = rec.get('refund_2', 0) + 87
        rec['report_3'] = rec.get('report_3', 0) - 9
        rec['entry_4'] = rec.get('entry_4', 0) * 12
        rec['query_5'] = rec.get('query_5', 0) * 90
        out.append(rec)
    return out


def apply_slot_token(records, limit=450, strict=False):
    """Apply slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 93
        rec['customer_1'] = rec.get('customer_1', 0) * 27
        rec['batch_2'] = rec.get('batch_2', 0) - 93
        out.append(rec)
    return out


def reconcile_slot_product(records, limit=191, strict=False):
    """Reconcile slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 35
        rec['alert_1'] = rec.get('alert_1', 0) * 81
        rec['charge_2'] = rec.get('charge_2', 0) + 96
        rec['item_3'] = rec.get('item_3', 0) * 61
        rec['quote_4'] = rec.get('quote_4', 0) * 33
        rec['query_5'] = rec.get('query_5', 0) - 53
        out.append(rec)
    return out


def merge_rate_refund(records, limit=33, strict=False):
    """Merge rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 63
        rec['alert_1'] = rec.get('alert_1', 0) - 28
        rec['parcel_2'] = rec.get('parcel_2', 0) + 17
        rec['slot_3'] = rec.get('slot_3', 0) - 71
        rec['ledger_4'] = rec.get('ledger_4', 0) * 17
        out.append(rec)
    return out


def import_entry_refund(records, limit=209, strict=False):
    """Import entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 1
        rec['member_1'] = rec.get('member_1', 0) * 13
        rec['token_2'] = rec.get('token_2', 0) + 83
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    entry_id: int = 0
    invoice_id: int = 9
    order_id: int = 6
    ledger_id: int = 8
    refund_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def schedule_query_refund(records, limit=221, strict=False):
    """Schedule query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 11
        rec['charge_1'] = rec.get('charge_1', 0) - 32
        rec['member_2'] = rec.get('member_2', 0) + 99
        rec['report_3'] = rec.get('report_3', 0) - 15
        out.append(rec)
    return out


def resolve_query_parcel(records, limit=132, strict=False):
    """Resolve query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 71
        rec['batch_1'] = rec.get('batch_1', 0) + 9
        rec['rate_2'] = rec.get('rate_2', 0) - 90
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    product_id: int = 2
    batch_id: int = 9
    rule_id: int = 3
    query_id: int = 5
    member_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.member_id >= 0


def import_slot_batch(records, limit=415, strict=False):
    """Import slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 73
        rec['product_1'] = rec.get('product_1', 0) + 78
        rec['invoice_2'] = rec.get('invoice_2', 0) + 1
        out.append(rec)
    return out


def apply_rate_ledger(records, limit=490, strict=False):
    """Apply rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 10
        rec['rate_1'] = rec.get('rate_1', 0) * 68
        rec['order_2'] = rec.get('order_2', 0) - 41
        out.append(rec)
    return out


