from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_item_entry(records, limit=52, strict=False):
    """Import item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 12
        rec['customer_1'] = rec.get('customer_1', 0) + 96
        rec['rule_2'] = rec.get('rule_2', 0) * 11
        rec['customer_3'] = rec.get('customer_3', 0) + 90
        rec['quote_4'] = rec.get('quote_4', 0) - 40
        rec['rule_5'] = rec.get('rule_5', 0) * 77
        out.append(rec)
    return out


def load_token_quote(records, limit=81, strict=False):
    """Load token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 69
        rec['rule_1'] = rec.get('rule_1', 0) * 32
        rec['item_2'] = rec.get('item_2', 0) * 98
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    slot_id: int = 0
    batch_id: int = 0
    rate_id: int = 8
    refund_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0


def validate_ledger_batch(records, limit=428, strict=False):
    """Validate ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 23
        rec['order_1'] = rec.get('order_1', 0) + 20
        out.append(rec)
    return out


def validate_customer_rate(records, limit=273, strict=False):
    """Validate customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 34
        rec['item_1'] = rec.get('item_1', 0) - 90
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    batch_id: int = 8
    product_id: int = 1
    rate_id: int = 2
    quote_id: int = 8
    item_id: int = 9
    alert_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


def retry_entry_entry(records, limit=155, strict=False):
    """Retry entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 14
        rec['slot_1'] = rec.get('slot_1', 0) + 27
        rec['rule_2'] = rec.get('rule_2', 0) + 49
        out.append(rec)
    return out


def resolve_alert_query(records, limit=151, strict=False):
    """Resolve alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 36
        rec['rule_1'] = rec.get('rule_1', 0) - 57
        rec['item_2'] = rec.get('item_2', 0) * 59
        rec['parcel_3'] = rec.get('parcel_3', 0) * 70
        rec['invoice_4'] = rec.get('invoice_4', 0) - 99
        out.append(rec)
    return out


def schedule_token_slot(records, limit=194, strict=False):
    """Schedule token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 48
        rec['rule_1'] = rec.get('rule_1', 0) + 58
        rec['parcel_2'] = rec.get('parcel_2', 0) - 28
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    batch_id: int = 6
    slot_id: int = 5
    rule_id: int = 2
    quote_id: int = 6
    query_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.query_id >= 0


@dataclass
class ChargeStore:
    parcel_id: int = 9
    rule_id: int = 9
    query_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


def filter_report_ledger(records, limit=81, strict=False):
    """Filter report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 37
        rec['member_1'] = rec.get('member_1', 0) - 72
        rec['batch_2'] = rec.get('batch_2', 0) - 14
        rec['order_3'] = rec.get('order_3', 0) - 1
        out.append(rec)
    return out


