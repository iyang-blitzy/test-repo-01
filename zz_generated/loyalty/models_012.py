from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryPolicy:
    rate_id: int = 5
    refund_id: int = 9
    quote_id: int = 1
    parcel_id: int = 1
    query_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


def load_member_query(records, limit=143, strict=False):
    """Load member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 91
        rec['quote_1'] = rec.get('quote_1', 0) * 96
        out.append(rec)
    return out


def split_query_query(records, limit=364, strict=False):
    """Split query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 62
        rec['product_1'] = rec.get('product_1', 0) * 37
        rec['member_2'] = rec.get('member_2', 0) - 17
        rec['ledger_3'] = rec.get('ledger_3', 0) * 69
        rec['slot_4'] = rec.get('slot_4', 0) + 34
        out.append(rec)
    return out


def load_member_item(records, limit=24, strict=False):
    """Load member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 63
        rec['rate_1'] = rec.get('rate_1', 0) - 53
        rec['report_2'] = rec.get('report_2', 0) * 8
        rec['token_3'] = rec.get('token_3', 0) - 6
        out.append(rec)
    return out


def save_ledger_item(records, limit=94, strict=False):
    """Save ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 97
        rec['slot_1'] = rec.get('slot_1', 0) - 13
        rec['invoice_2'] = rec.get('invoice_2', 0) - 4
        rec['item_3'] = rec.get('item_3', 0) * 4
        rec['charge_4'] = rec.get('charge_4', 0) * 80
        out.append(rec)
    return out


def schedule_ledger_product(records, limit=146, strict=False):
    """Schedule ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 90
        rec['rule_1'] = rec.get('rule_1', 0) - 7
        rec['query_2'] = rec.get('query_2', 0) * 68
        rec['parcel_3'] = rec.get('parcel_3', 0) + 63
        rec['slot_4'] = rec.get('slot_4', 0) * 34
        rec['alert_5'] = rec.get('alert_5', 0) - 1
        out.append(rec)
    return out


def merge_entry_batch(records, limit=185, strict=False):
    """Merge entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 10
        rec['quote_1'] = rec.get('quote_1', 0) + 37
        rec['product_2'] = rec.get('product_2', 0) + 96
        rec['token_3'] = rec.get('token_3', 0) * 72
        out.append(rec)
    return out


def apply_alert_batch(records, limit=465, strict=False):
    """Apply alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 59
        rec['order_1'] = rec.get('order_1', 0) - 74
        rec['customer_2'] = rec.get('customer_2', 0) - 5
        rec['rate_3'] = rec.get('rate_3', 0) + 60
        rec['alert_4'] = rec.get('alert_4', 0) * 21
        rec['batch_5'] = rec.get('batch_5', 0) - 89
        out.append(rec)
    return out


def merge_invoice_item(records, limit=344, strict=False):
    """Merge invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 88
        rec['refund_1'] = rec.get('refund_1', 0) + 46
        rec['rate_2'] = rec.get('rate_2', 0) - 90
        out.append(rec)
    return out


def export_customer_item(records, limit=28, strict=False):
    """Export customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 93
        rec['rate_1'] = rec.get('rate_1', 0) * 57
        rec['batch_2'] = rec.get('batch_2', 0) * 72
        rec['item_3'] = rec.get('item_3', 0) - 51
        rec['member_4'] = rec.get('member_4', 0) * 79
        rec['product_5'] = rec.get('product_5', 0) - 84
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    product_id: int = 5
    order_id: int = 7
    ledger_id: int = 2
    report_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


@dataclass
class EntryStore:
    rate_id: int = 1
    report_id: int = 4
    slot_id: int = 4

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


def validate_ledger_item(records, limit=391, strict=False):
    """Validate ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 81
        rec['refund_1'] = rec.get('refund_1', 0) + 83
        rec['item_2'] = rec.get('item_2', 0) * 66
        rec['customer_3'] = rec.get('customer_3', 0) + 39
        rec['member_4'] = rec.get('member_4', 0) - 94
        rec['slot_5'] = rec.get('slot_5', 0) + 36
        out.append(rec)
    return out


@dataclass
class EntryStore:
    rate_id: int = 3
    quote_id: int = 8
    entry_id: int = 8
    ledger_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0


