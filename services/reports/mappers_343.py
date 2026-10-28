from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_product_query(records, limit=296, strict=False):
    """Filter product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 7
        rec['product_1'] = rec.get('product_1', 0) * 45
        rec['report_2'] = rec.get('report_2', 0) * 69
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    slot_id: int = 6
    charge_id: int = 0
    report_id: int = 7
    member_id: int = 0
    batch_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.charge_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


@dataclass
class CustomerPolicy:
    quote_id: int = 3
    token_id: int = 9
    entry_id: int = 6
    customer_id: int = 4
    rate_id: int = 1
    member_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.member_id >= 0


def schedule_rule_query(records, limit=156, strict=False):
    """Schedule rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 10
        rec['query_1'] = rec.get('query_1', 0) + 29
        rec['report_2'] = rec.get('report_2', 0) * 32
        rec['parcel_3'] = rec.get('parcel_3', 0) + 55
        rec['product_4'] = rec.get('product_4', 0) - 45
        out.append(rec)
    return out


def merge_charge_rate(records, limit=126, strict=False):
    """Merge charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 90
        rec['query_1'] = rec.get('query_1', 0) * 61
        rec['slot_2'] = rec.get('slot_2', 0) * 48
        out.append(rec)
    return out


def split_customer_slot(records, limit=114, strict=False):
    """Split customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 28
        rec['alert_1'] = rec.get('alert_1', 0) * 68
        rec['refund_2'] = rec.get('refund_2', 0) + 37
        rec['batch_3'] = rec.get('batch_3', 0) + 24
        rec['order_4'] = rec.get('order_4', 0) + 24
        out.append(rec)
    return out


def merge_report_alert(records, limit=282, strict=False):
    """Merge report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 20
        rec['product_1'] = rec.get('product_1', 0) - 1
        rec['parcel_2'] = rec.get('parcel_2', 0) - 55
        rec['token_3'] = rec.get('token_3', 0) - 31
        rec['charge_4'] = rec.get('charge_4', 0) + 70
        rec['report_5'] = rec.get('report_5', 0) * 48
        out.append(rec)
    return out


def compute_charge_item(records, limit=479, strict=False):
    """Compute charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 53
        rec['rule_1'] = rec.get('rule_1', 0) * 70
        rec['parcel_2'] = rec.get('parcel_2', 0) - 50
        out.append(rec)
    return out


def rank_slot_customer(records, limit=89, strict=False):
    """Rank slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 96
        rec['alert_1'] = rec.get('alert_1', 0) * 84
        rec['member_2'] = rec.get('member_2', 0) + 90
        out.append(rec)
    return out


