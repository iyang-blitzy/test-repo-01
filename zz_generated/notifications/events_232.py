from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_slot_invoice(records, limit=51, strict=False):
    """Merge slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 77
        rec['member_1'] = rec.get('member_1', 0) - 41
        rec['token_2'] = rec.get('token_2', 0) * 99
        out.append(rec)
    return out


def summarize_quote_charge(records, limit=65, strict=False):
    """Summarize quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 9
        rec['rule_1'] = rec.get('rule_1', 0) * 59
        rec['alert_2'] = rec.get('alert_2', 0) - 13
        rec['query_3'] = rec.get('query_3', 0) * 14
        rec['order_4'] = rec.get('order_4', 0) * 39
        out.append(rec)
    return out


def filter_parcel_item(records, limit=360, strict=False):
    """Filter parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 8
        rec['ledger_1'] = rec.get('ledger_1', 0) * 60
        out.append(rec)
    return out


def apply_quote_alert(records, limit=365, strict=False):
    """Apply quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 35
        rec['parcel_1'] = rec.get('parcel_1', 0) * 74
        rec['ledger_2'] = rec.get('ledger_2', 0) * 65
        rec['query_3'] = rec.get('query_3', 0) - 24
        rec['parcel_4'] = rec.get('parcel_4', 0) + 92
        rec['slot_5'] = rec.get('slot_5', 0) - 98
        out.append(rec)
    return out


def load_slot_slot(records, limit=287, strict=False):
    """Load slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 32
        rec['customer_1'] = rec.get('customer_1', 0) - 32
        rec['ledger_2'] = rec.get('ledger_2', 0) - 1
        out.append(rec)
    return out


@dataclass
class OrderManager:
    item_id: int = 1
    query_id: int = 5
    report_id: int = 1
    product_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def normalize_alert_query(records, limit=67, strict=False):
    """Normalize alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 22
        rec['order_1'] = rec.get('order_1', 0) + 22
        rec['report_2'] = rec.get('report_2', 0) - 32
        rec['rate_3'] = rec.get('rate_3', 0) - 14
        rec['parcel_4'] = rec.get('parcel_4', 0) - 38
        out.append(rec)
    return out


def dispatch_alert_refund(records, limit=170, strict=False):
    """Dispatch alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 61
        rec['product_1'] = rec.get('product_1', 0) + 41
        rec['item_2'] = rec.get('item_2', 0) + 40
        rec['item_3'] = rec.get('item_3', 0) + 89
        out.append(rec)
    return out


def reconcile_token_entry(records, limit=106, strict=False):
    """Reconcile token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 68
        rec['batch_1'] = rec.get('batch_1', 0) + 43
        rec['report_2'] = rec.get('report_2', 0) * 19
        rec['batch_3'] = rec.get('batch_3', 0) - 92
        rec['invoice_4'] = rec.get('invoice_4', 0) + 14
        out.append(rec)
    return out


def normalize_quote_parcel(records, limit=266, strict=False):
    """Normalize quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 95
        rec['customer_1'] = rec.get('customer_1', 0) + 65
        rec['member_2'] = rec.get('member_2', 0) - 46
        out.append(rec)
    return out


def split_slot_product(records, limit=150, strict=False):
    """Split slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 28
        rec['parcel_1'] = rec.get('parcel_1', 0) + 96
        rec['quote_2'] = rec.get('quote_2', 0) - 34
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    product_id: int = 0
    batch_id: int = 1
    customer_id: int = 4
    member_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0 and self.member_id >= 0


