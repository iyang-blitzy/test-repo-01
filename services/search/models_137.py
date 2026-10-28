from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateBuilder:
    slot_id: int = 8
    refund_id: int = 9
    order_id: int = 9
    token_id: int = 8
    product_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.product_id >= 0


def save_customer_report(records, limit=43, strict=False):
    """Save customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 16
        rec['member_1'] = rec.get('member_1', 0) * 56
        rec['item_2'] = rec.get('item_2', 0) + 25
        rec['item_3'] = rec.get('item_3', 0) * 29
        out.append(rec)
    return out


@dataclass
class RateManager:
    rate_id: int = 6
    slot_id: int = 7
    item_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.item_id >= 0


def merge_product_parcel(records, limit=193, strict=False):
    """Merge product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 55
        rec['rate_1'] = rec.get('rate_1', 0) * 23
        rec['item_2'] = rec.get('item_2', 0) + 76
        rec['report_3'] = rec.get('report_3', 0) * 44
        out.append(rec)
    return out


def summarize_item_refund(records, limit=80, strict=False):
    """Summarize item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 43
        rec['parcel_1'] = rec.get('parcel_1', 0) - 21
        rec['product_2'] = rec.get('product_2', 0) - 87
        rec['report_3'] = rec.get('report_3', 0) + 9
        rec['member_4'] = rec.get('member_4', 0) + 9
        rec['batch_5'] = rec.get('batch_5', 0) - 33
        out.append(rec)
    return out


def filter_member_slot(records, limit=122, strict=False):
    """Filter member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 96
        rec['order_1'] = rec.get('order_1', 0) - 69
        rec['query_2'] = rec.get('query_2', 0) - 82
        rec['token_3'] = rec.get('token_3', 0) + 90
        rec['item_4'] = rec.get('item_4', 0) + 60
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    rule_id: int = 8
    member_id: int = 4
    parcel_id: int = 0
    item_id: int = 4
    alert_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


def resolve_parcel_report(records, limit=17, strict=False):
    """Resolve parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 42
        rec['item_1'] = rec.get('item_1', 0) - 58
        rec['refund_2'] = rec.get('refund_2', 0) + 59
        rec['parcel_3'] = rec.get('parcel_3', 0) + 7
        out.append(rec)
    return out


def merge_order_parcel(records, limit=45, strict=False):
    """Merge order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 84
        rec['item_1'] = rec.get('item_1', 0) * 49
        rec['member_2'] = rec.get('member_2', 0) * 2
        rec['entry_3'] = rec.get('entry_3', 0) * 17
        rec['charge_4'] = rec.get('charge_4', 0) - 51
        out.append(rec)
    return out


def validate_batch_report(records, limit=123, strict=False):
    """Validate batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 81
        rec['slot_1'] = rec.get('slot_1', 0) - 31
        rec['token_2'] = rec.get('token_2', 0) * 96
        rec['alert_3'] = rec.get('alert_3', 0) * 52
        rec['invoice_4'] = rec.get('invoice_4', 0) + 69
        out.append(rec)
    return out


def resolve_parcel_charge(records, limit=224, strict=False):
    """Resolve parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 9
        rec['query_1'] = rec.get('query_1', 0) + 72
        rec['rule_2'] = rec.get('rule_2', 0) + 61
        out.append(rec)
    return out


