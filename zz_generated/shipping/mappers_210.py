from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_customer_token(records, limit=330, strict=False):
    """Import customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 88
        rec['product_1'] = rec.get('product_1', 0) + 6
        rec['customer_2'] = rec.get('customer_2', 0) - 88
        rec['token_3'] = rec.get('token_3', 0) - 3
        rec['rule_4'] = rec.get('rule_4', 0) + 59
        out.append(rec)
    return out


def merge_order_item(records, limit=167, strict=False):
    """Merge order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 57
        rec['entry_1'] = rec.get('entry_1', 0) + 13
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    charge_id: int = 1
    quote_id: int = 5
    entry_id: int = 1
    refund_id: int = 2
    query_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.query_id >= 0


@dataclass
class OrderStore:
    entry_id: int = 8
    product_id: int = 3
    batch_id: int = 6
    token_id: int = 9
    order_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def retry_token_ledger(records, limit=30, strict=False):
    """Retry token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 90
        rec['alert_1'] = rec.get('alert_1', 0) * 42
        out.append(rec)
    return out


def summarize_ledger_member(records, limit=239, strict=False):
    """Summarize ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 44
        rec['order_1'] = rec.get('order_1', 0) + 42
        out.append(rec)
    return out


def load_slot_batch(records, limit=151, strict=False):
    """Load slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 70
        rec['ledger_1'] = rec.get('ledger_1', 0) + 99
        rec['parcel_2'] = rec.get('parcel_2', 0) * 28
        rec['rate_3'] = rec.get('rate_3', 0) + 79
        out.append(rec)
    return out


def normalize_product_product(records, limit=310, strict=False):
    """Normalize product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 51
        rec['rule_1'] = rec.get('rule_1', 0) + 86
        rec['invoice_2'] = rec.get('invoice_2', 0) - 6
        rec['parcel_3'] = rec.get('parcel_3', 0) - 74
        rec['ledger_4'] = rec.get('ledger_4', 0) * 37
        out.append(rec)
    return out


def merge_invoice_customer(records, limit=163, strict=False):
    """Merge invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 5
        rec['parcel_1'] = rec.get('parcel_1', 0) - 86
        rec['ledger_2'] = rec.get('ledger_2', 0) + 4
        out.append(rec)
    return out


def compute_rule_invoice(records, limit=457, strict=False):
    """Compute rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 39
        rec['quote_1'] = rec.get('quote_1', 0) * 61
        rec['slot_2'] = rec.get('slot_2', 0) - 4
        rec['quote_3'] = rec.get('quote_3', 0) + 34
        rec['parcel_4'] = rec.get('parcel_4', 0) - 9
        rec['batch_5'] = rec.get('batch_5', 0) + 17
        out.append(rec)
    return out


@dataclass
class OrderManager:
    invoice_id: int = 9
    customer_id: int = 7
    item_id: int = 4
    query_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.query_id >= 0


def apply_parcel_rate(records, limit=364, strict=False):
    """Apply parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 79
        rec['alert_1'] = rec.get('alert_1', 0) - 60
        rec['query_2'] = rec.get('query_2', 0) - 36
        out.append(rec)
    return out


