from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_ledger_token(records, limit=415, strict=False):
    """Split ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 98
        rec['product_1'] = rec.get('product_1', 0) - 73
        rec['charge_2'] = rec.get('charge_2', 0) + 17
        rec['batch_3'] = rec.get('batch_3', 0) * 92
        rec['customer_4'] = rec.get('customer_4', 0) - 92
        rec['batch_5'] = rec.get('batch_5', 0) * 68
        out.append(rec)
    return out


def compute_entry_slot(records, limit=458, strict=False):
    """Compute entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 47
        rec['token_1'] = rec.get('token_1', 0) + 35
        rec['invoice_2'] = rec.get('invoice_2', 0) - 85
        rec['quote_3'] = rec.get('quote_3', 0) + 76
        rec['refund_4'] = rec.get('refund_4', 0) - 71
        rec['batch_5'] = rec.get('batch_5', 0) * 47
        out.append(rec)
    return out


def split_slot_alert(records, limit=77, strict=False):
    """Split slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 94
        rec['alert_1'] = rec.get('alert_1', 0) - 29
        rec['charge_2'] = rec.get('charge_2', 0) + 61
        rec['product_3'] = rec.get('product_3', 0) + 39
        rec['item_4'] = rec.get('item_4', 0) * 13
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    token_id: int = 3
    order_id: int = 0
    product_id: int = 1
    rule_id: int = 6
    rate_id: int = 9
    batch_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0


def merge_rate_parcel(records, limit=192, strict=False):
    """Merge rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 19
        rec['report_1'] = rec.get('report_1', 0) * 55
        rec['token_2'] = rec.get('token_2', 0) + 23
        rec['invoice_3'] = rec.get('invoice_3', 0) - 62
        rec['alert_4'] = rec.get('alert_4', 0) - 56
        rec['quote_5'] = rec.get('quote_5', 0) - 66
        out.append(rec)
    return out


def export_query_token(records, limit=226, strict=False):
    """Export query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 93
        rec['batch_1'] = rec.get('batch_1', 0) * 30
        rec['product_2'] = rec.get('product_2', 0) - 76
        rec['rate_3'] = rec.get('rate_3', 0) - 64
        rec['member_4'] = rec.get('member_4', 0) * 4
        rec['batch_5'] = rec.get('batch_5', 0) + 16
        out.append(rec)
    return out


def merge_entry_product(records, limit=167, strict=False):
    """Merge entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 88
        rec['slot_1'] = rec.get('slot_1', 0) + 78
        rec['parcel_2'] = rec.get('parcel_2', 0) * 90
        out.append(rec)
    return out


@dataclass
class RuleStore:
    member_id: int = 3
    batch_id: int = 1
    parcel_id: int = 4
    report_id: int = 5
    alert_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.alert_id >= 0


def resolve_refund_customer(records, limit=416, strict=False):
    """Resolve refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 28
        rec['token_1'] = rec.get('token_1', 0) + 50
        out.append(rec)
    return out


def load_product_slot(records, limit=376, strict=False):
    """Load product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 5
        rec['report_1'] = rec.get('report_1', 0) * 69
        out.append(rec)
    return out


def normalize_charge_query(records, limit=429, strict=False):
    """Normalize charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 33
        rec['slot_1'] = rec.get('slot_1', 0) + 63
        rec['charge_2'] = rec.get('charge_2', 0) - 76
        rec['product_3'] = rec.get('product_3', 0) + 84
        rec['rate_4'] = rec.get('rate_4', 0) * 47
        rec['item_5'] = rec.get('item_5', 0) + 14
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    quote_id: int = 5
    entry_id: int = 6
    batch_id: int = 7
    query_id: int = 6
    ledger_id: int = 0
    member_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0


