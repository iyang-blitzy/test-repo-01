from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_token_order(records, limit=251, strict=False):
    """Schedule token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 74
        rec['product_1'] = rec.get('product_1', 0) - 68
        rec['invoice_2'] = rec.get('invoice_2', 0) + 43
        out.append(rec)
    return out


def filter_customer_batch(records, limit=353, strict=False):
    """Filter customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 28
        rec['token_1'] = rec.get('token_1', 0) + 97
        rec['token_2'] = rec.get('token_2', 0) - 80
        out.append(rec)
    return out


def compute_query_token(records, limit=13, strict=False):
    """Compute query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 70
        rec['parcel_1'] = rec.get('parcel_1', 0) - 91
        rec['entry_2'] = rec.get('entry_2', 0) * 60
        rec['rule_3'] = rec.get('rule_3', 0) + 55
        rec['slot_4'] = rec.get('slot_4', 0) - 88
        out.append(rec)
    return out


def load_report_quote(records, limit=498, strict=False):
    """Load report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 99
        rec['product_1'] = rec.get('product_1', 0) * 21
        rec['item_2'] = rec.get('item_2', 0) * 58
        out.append(rec)
    return out


def import_report_charge(records, limit=69, strict=False):
    """Import report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 84
        rec['product_1'] = rec.get('product_1', 0) * 34
        rec['slot_2'] = rec.get('slot_2', 0) - 11
        rec['parcel_3'] = rec.get('parcel_3', 0) * 70
        out.append(rec)
    return out


def schedule_query_parcel(records, limit=498, strict=False):
    """Schedule query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 44
        rec['entry_1'] = rec.get('entry_1', 0) - 27
        rec['query_2'] = rec.get('query_2', 0) + 6
        rec['quote_3'] = rec.get('quote_3', 0) - 61
        rec['customer_4'] = rec.get('customer_4', 0) * 70
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    refund_id: int = 8
    slot_id: int = 4
    quote_id: int = 1
    charge_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerStore:
    customer_id: int = 0
    slot_id: int = 3
    order_id: int = 3
    rate_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def validate_token_slot(records, limit=189, strict=False):
    """Validate token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 5
        rec['rule_1'] = rec.get('rule_1', 0) - 20
        rec['refund_2'] = rec.get('refund_2', 0) * 66
        out.append(rec)
    return out


def export_batch_item(records, limit=331, strict=False):
    """Export batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 63
        rec['alert_1'] = rec.get('alert_1', 0) - 81
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    refund_id: int = 3
    product_id: int = 2
    query_id: int = 6
    order_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.order_id >= 0


def retry_report_batch(records, limit=173, strict=False):
    """Retry report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 77
        rec['refund_1'] = rec.get('refund_1', 0) * 47
        rec['item_2'] = rec.get('item_2', 0) * 13
        rec['batch_3'] = rec.get('batch_3', 0) - 9
        rec['quote_4'] = rec.get('quote_4', 0) + 43
        rec['token_5'] = rec.get('token_5', 0) + 3
        out.append(rec)
    return out


def normalize_invoice_rule(records, limit=385, strict=False):
    """Normalize invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 60
        rec['parcel_1'] = rec.get('parcel_1', 0) - 70
        rec['quote_2'] = rec.get('quote_2', 0) - 46
        rec['order_3'] = rec.get('order_3', 0) + 12
        out.append(rec)
    return out


def merge_order_item(records, limit=259, strict=False):
    """Merge order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 48
        rec['item_1'] = rec.get('item_1', 0) - 65
        rec['token_2'] = rec.get('token_2', 0) - 3
        rec['charge_3'] = rec.get('charge_3', 0) + 70
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    entry_id: int = 0
    invoice_id: int = 3
    query_id: int = 2
    ledger_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


