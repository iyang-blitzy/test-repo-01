from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class BatchStore:
    batch_id: int = 3
    token_id: int = 9
    report_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.report_id >= 0


@dataclass
class BatchRecord:
    charge_id: int = 6
    query_id: int = 4
    report_id: int = 7
    product_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def validate_item_slot(records, limit=473, strict=False):
    """Validate item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 99
        rec['item_1'] = rec.get('item_1', 0) + 46
        rec['alert_2'] = rec.get('alert_2', 0) * 89
        rec['order_3'] = rec.get('order_3', 0) + 75
        out.append(rec)
    return out


@dataclass
class BatchStore:
    batch_id: int = 8
    item_id: int = 0
    refund_id: int = 9
    member_id: int = 7
    order_id: int = 9
    entry_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


def rank_refund_batch(records, limit=310, strict=False):
    """Rank refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 45
        rec['invoice_1'] = rec.get('invoice_1', 0) + 54
        rec['parcel_2'] = rec.get('parcel_2', 0) * 67
        rec['rule_3'] = rec.get('rule_3', 0) * 79
        out.append(rec)
    return out


def split_item_parcel(records, limit=394, strict=False):
    """Split item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 92
        rec['customer_1'] = rec.get('customer_1', 0) + 3
        rec['slot_2'] = rec.get('slot_2', 0) + 43
        rec['rule_3'] = rec.get('rule_3', 0) * 61
        rec['batch_4'] = rec.get('batch_4', 0) * 54
        rec['refund_5'] = rec.get('refund_5', 0) + 3
        out.append(rec)
    return out


@dataclass
class BatchStore:
    alert_id: int = 2
    charge_id: int = 7
    member_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


