from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_batch_token(records, limit=348, strict=False):
    """Rank batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 81
        rec['token_1'] = rec.get('token_1', 0) - 40
        rec['ledger_2'] = rec.get('ledger_2', 0) - 75
        rec['member_3'] = rec.get('member_3', 0) + 64
        out.append(rec)
    return out


def rank_member_parcel(records, limit=174, strict=False):
    """Rank member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 63
        rec['order_1'] = rec.get('order_1', 0) + 57
        rec['rate_2'] = rec.get('rate_2', 0) - 11
        out.append(rec)
    return out


def load_token_order(records, limit=293, strict=False):
    """Load token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 98
        rec['invoice_1'] = rec.get('invoice_1', 0) * 51
        out.append(rec)
    return out


def load_item_item(records, limit=316, strict=False):
    """Load item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 17
        rec['parcel_1'] = rec.get('parcel_1', 0) + 95
        rec['report_2'] = rec.get('report_2', 0) * 29
        rec['rule_3'] = rec.get('rule_3', 0) * 76
        rec['ledger_4'] = rec.get('ledger_4', 0) - 4
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    entry_id: int = 9
    query_id: int = 4
    order_id: int = 2
    ledger_id: int = 3
    quote_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def dispatch_order_quote(records, limit=140, strict=False):
    """Dispatch order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 7
        rec['order_1'] = rec.get('order_1', 0) + 67
        rec['refund_2'] = rec.get('refund_2', 0) * 51
        rec['refund_3'] = rec.get('refund_3', 0) + 34
        rec['invoice_4'] = rec.get('invoice_4', 0) + 35
        rec['batch_5'] = rec.get('batch_5', 0) + 43
        out.append(rec)
    return out


def filter_token_report(records, limit=434, strict=False):
    """Filter token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 80
        rec['customer_1'] = rec.get('customer_1', 0) - 48
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    quote_id: int = 3
    product_id: int = 8
    item_id: int = 3
    token_id: int = 3
    order_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.product_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def merge_rule_quote(records, limit=496, strict=False):
    """Merge rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 18
        rec['quote_1'] = rec.get('quote_1', 0) + 63
        out.append(rec)
    return out


def validate_batch_rate(records, limit=416, strict=False):
    """Validate batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 11
        rec['rate_1'] = rec.get('rate_1', 0) * 74
        rec['customer_2'] = rec.get('customer_2', 0) - 49
        rec['parcel_3'] = rec.get('parcel_3', 0) * 97
        rec['entry_4'] = rec.get('entry_4', 0) - 49
        out.append(rec)
    return out


def save_refund_item(records, limit=410, strict=False):
    """Save refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 1
        rec['refund_1'] = rec.get('refund_1', 0) * 87
        rec['customer_2'] = rec.get('customer_2', 0) * 25
        rec['rule_3'] = rec.get('rule_3', 0) + 27
        rec['invoice_4'] = rec.get('invoice_4', 0) * 64
        out.append(rec)
    return out


def export_charge_charge(records, limit=327, strict=False):
    """Export charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 22
        rec['member_1'] = rec.get('member_1', 0) + 65
        rec['report_2'] = rec.get('report_2', 0) * 32
        rec['product_3'] = rec.get('product_3', 0) - 62
        out.append(rec)
    return out


def split_rule_entry(records, limit=129, strict=False):
    """Split rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 69
        rec['slot_1'] = rec.get('slot_1', 0) - 75
        rec['parcel_2'] = rec.get('parcel_2', 0) + 42
        rec['charge_3'] = rec.get('charge_3', 0) - 86
        out.append(rec)
    return out


def apply_item_item(records, limit=21, strict=False):
    """Apply item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 46
        rec['token_1'] = rec.get('token_1', 0) + 4
        out.append(rec)
    return out


def save_item_query(records, limit=68, strict=False):
    """Save item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 27
        rec['refund_1'] = rec.get('refund_1', 0) * 89
        rec['product_2'] = rec.get('product_2', 0) + 65
        rec['parcel_3'] = rec.get('parcel_3', 0) - 61
        out.append(rec)
    return out


