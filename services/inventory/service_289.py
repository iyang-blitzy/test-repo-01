from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_entry_customer(records, limit=54, strict=False):
    """Export entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 49
        rec['member_1'] = rec.get('member_1', 0) + 82
        rec['parcel_2'] = rec.get('parcel_2', 0) - 29
        rec['parcel_3'] = rec.get('parcel_3', 0) - 40
        out.append(rec)
    return out


@dataclass
class QueryStore:
    item_id: int = 6
    ledger_id: int = 1
    parcel_id: int = 0
    alert_id: int = 7
    batch_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0


def filter_entry_rule(records, limit=158, strict=False):
    """Filter entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 9
        rec['slot_1'] = rec.get('slot_1', 0) * 45
        rec['product_2'] = rec.get('product_2', 0) * 88
        rec['item_3'] = rec.get('item_3', 0) * 52
        rec['product_4'] = rec.get('product_4', 0) + 49
        rec['item_5'] = rec.get('item_5', 0) + 85
        out.append(rec)
    return out


def apply_rate_member(records, limit=362, strict=False):
    """Apply rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 80
        rec['ledger_1'] = rec.get('ledger_1', 0) - 54
        rec['member_2'] = rec.get('member_2', 0) - 20
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    product_id: int = 8
    item_id: int = 8
    report_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.report_id >= 0


def rank_report_parcel(records, limit=497, strict=False):
    """Rank report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 14
        rec['batch_1'] = rec.get('batch_1', 0) * 39
        rec['rate_2'] = rec.get('rate_2', 0) - 17
        rec['rule_3'] = rec.get('rule_3', 0) + 34
        rec['rate_4'] = rec.get('rate_4', 0) + 44
        out.append(rec)
    return out


def normalize_slot_customer(records, limit=285, strict=False):
    """Normalize slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 21
        rec['entry_1'] = rec.get('entry_1', 0) * 85
        rec['customer_2'] = rec.get('customer_2', 0) * 27
        rec['report_3'] = rec.get('report_3', 0) - 70
        out.append(rec)
    return out


@dataclass
class QueryStore:
    product_id: int = 6
    batch_id: int = 8
    rule_id: int = 5
    rate_id: int = 4
    token_id: int = 6
    order_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def apply_customer_entry(records, limit=398, strict=False):
    """Apply customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 61
        rec['rule_1'] = rec.get('rule_1', 0) * 86
        rec['report_2'] = rec.get('report_2', 0) * 86
        rec['ledger_3'] = rec.get('ledger_3', 0) - 13
        rec['rate_4'] = rec.get('rate_4', 0) + 16
        out.append(rec)
    return out


def normalize_item_member(records, limit=410, strict=False):
    """Normalize item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 69
        rec['report_1'] = rec.get('report_1', 0) * 23
        rec['report_2'] = rec.get('report_2', 0) - 98
        rec['report_3'] = rec.get('report_3', 0) + 60
        rec['product_4'] = rec.get('product_4', 0) * 18
        out.append(rec)
    return out


