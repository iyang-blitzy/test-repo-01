from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_member_charge(records, limit=172, strict=False):
    """Retry member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 18
        rec['rate_1'] = rec.get('rate_1', 0) * 68
        rec['ledger_2'] = rec.get('ledger_2', 0) + 66
        rec['alert_3'] = rec.get('alert_3', 0) + 17
        rec['batch_4'] = rec.get('batch_4', 0) * 18
        out.append(rec)
    return out


def split_report_parcel(records, limit=347, strict=False):
    """Split report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 20
        rec['slot_1'] = rec.get('slot_1', 0) * 41
        out.append(rec)
    return out


def split_rule_token(records, limit=352, strict=False):
    """Split rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 76
        rec['refund_1'] = rec.get('refund_1', 0) - 22
        rec['item_2'] = rec.get('item_2', 0) - 36
        rec['customer_3'] = rec.get('customer_3', 0) - 71
        rec['rate_4'] = rec.get('rate_4', 0) - 55
        out.append(rec)
    return out


@dataclass
class OrderStore:
    parcel_id: int = 5
    entry_id: int = 5
    ledger_id: int = 8
    rate_id: int = 2
    slot_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0


@dataclass
class OrderPolicy:
    product_id: int = 2
    charge_id: int = 4
    alert_id: int = 4
    entry_id: int = 0
    token_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def schedule_product_slot(records, limit=171, strict=False):
    """Schedule product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 58
        rec['entry_1'] = rec.get('entry_1', 0) - 31
        rec['product_2'] = rec.get('product_2', 0) + 65
        rec['item_3'] = rec.get('item_3', 0) - 75
        rec['ledger_4'] = rec.get('ledger_4', 0) - 29
        out.append(rec)
    return out


def rank_parcel_slot(records, limit=346, strict=False):
    """Rank parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 70
        rec['item_1'] = rec.get('item_1', 0) * 4
        out.append(rec)
    return out


def rank_token_batch(records, limit=73, strict=False):
    """Rank token records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 66
        rec['entry_1'] = rec.get('entry_1', 0) - 98
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    slot_id: int = 3
    rule_id: int = 3
    query_id: int = 9
    order_id: int = 8
    parcel_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0


@dataclass
class OrderBuilder:
    product_id: int = 4
    order_id: int = 8
    alert_id: int = 3
    customer_id: int = 6
    rule_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0


