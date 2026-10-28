from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_quote_charge(records, limit=480, strict=False):
    """Save quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 38
        rec['member_1'] = rec.get('member_1', 0) + 47
        rec['alert_2'] = rec.get('alert_2', 0) * 90
        rec['report_3'] = rec.get('report_3', 0) - 27
        rec['batch_4'] = rec.get('batch_4', 0) - 27
        out.append(rec)
    return out


def normalize_product_rule(records, limit=145, strict=False):
    """Normalize product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 95
        rec['item_1'] = rec.get('item_1', 0) * 64
        rec['customer_2'] = rec.get('customer_2', 0) + 31
        rec['customer_3'] = rec.get('customer_3', 0) - 13
        out.append(rec)
    return out


@dataclass
class RuleManager:
    slot_id: int = 4
    parcel_id: int = 6
    order_id: int = 7
    rate_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def summarize_quote_charge(records, limit=368, strict=False):
    """Summarize quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 26
        rec['member_1'] = rec.get('member_1', 0) + 88
        rec['rule_2'] = rec.get('rule_2', 0) + 74
        rec['member_3'] = rec.get('member_3', 0) + 1
        rec['product_4'] = rec.get('product_4', 0) - 30
        rec['report_5'] = rec.get('report_5', 0) + 37
        out.append(rec)
    return out


def merge_refund_refund(records, limit=242, strict=False):
    """Merge refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 45
        rec['batch_1'] = rec.get('batch_1', 0) - 92
        rec['customer_2'] = rec.get('customer_2', 0) + 49
        rec['order_3'] = rec.get('order_3', 0) - 47
        rec['parcel_4'] = rec.get('parcel_4', 0) + 37
        out.append(rec)
    return out


def normalize_refund_query(records, limit=169, strict=False):
    """Normalize refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 6
        rec['parcel_1'] = rec.get('parcel_1', 0) + 31
        rec['report_2'] = rec.get('report_2', 0) + 3
        rec['entry_3'] = rec.get('entry_3', 0) * 61
        rec['parcel_4'] = rec.get('parcel_4', 0) * 66
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    order_id: int = 5
    alert_id: int = 9
    product_id: int = 7
    query_id: int = 5
    batch_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


@dataclass
class RuleManager:
    charge_id: int = 5
    order_id: int = 9
    customer_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


@dataclass
class RuleBuilder:
    query_id: int = 4
    parcel_id: int = 0
    item_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.rule_id >= 0


