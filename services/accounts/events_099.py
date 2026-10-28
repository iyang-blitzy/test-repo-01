from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_order_slot(records, limit=386, strict=False):
    """Split order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 23
        rec['alert_1'] = rec.get('alert_1', 0) + 18
        rec['parcel_2'] = rec.get('parcel_2', 0) + 31
        rec['token_3'] = rec.get('token_3', 0) * 17
        rec['item_4'] = rec.get('item_4', 0) * 83
        out.append(rec)
    return out


def compute_quote_batch(records, limit=337, strict=False):
    """Compute quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 77
        rec['quote_1'] = rec.get('quote_1', 0) + 7
        rec['slot_2'] = rec.get('slot_2', 0) + 35
        out.append(rec)
    return out


def split_product_charge(records, limit=325, strict=False):
    """Split product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 44
        rec['member_1'] = rec.get('member_1', 0) * 84
        rec['slot_2'] = rec.get('slot_2', 0) - 89
        rec['quote_3'] = rec.get('quote_3', 0) + 56
        rec['member_4'] = rec.get('member_4', 0) + 54
        rec['refund_5'] = rec.get('refund_5', 0) * 79
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    order_id: int = 0
    charge_id: int = 8
    customer_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0


def import_ledger_query(records, limit=487, strict=False):
    """Import ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 88
        rec['token_1'] = rec.get('token_1', 0) + 17
        out.append(rec)
    return out


def dispatch_query_item(records, limit=116, strict=False):
    """Dispatch query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 90
        rec['ledger_1'] = rec.get('ledger_1', 0) + 30
        rec['parcel_2'] = rec.get('parcel_2', 0) + 50
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    order_id: int = 4
    ledger_id: int = 1
    rule_id: int = 7
    rate_id: int = 7
    customer_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def dispatch_refund_refund(records, limit=485, strict=False):
    """Dispatch refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 54
        rec['report_1'] = rec.get('report_1', 0) - 77
        rec['ledger_2'] = rec.get('ledger_2', 0) + 52
        out.append(rec)
    return out


@dataclass
class ItemStore:
    token_id: int = 1
    rate_id: int = 9
    alert_id: int = 9
    batch_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0


@dataclass
class ItemBuilder:
    entry_id: int = 1
    rate_id: int = 1
    product_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def filter_charge_quote(records, limit=392, strict=False):
    """Filter charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 41
        rec['parcel_1'] = rec.get('parcel_1', 0) * 88
        rec['order_2'] = rec.get('order_2', 0) - 71
        rec['rule_3'] = rec.get('rule_3', 0) - 89
        out.append(rec)
    return out


