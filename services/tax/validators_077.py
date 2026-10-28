from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_member_ledger(records, limit=349, strict=False):
    """Resolve member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 19
        rec['query_1'] = rec.get('query_1', 0) * 49
        rec['token_2'] = rec.get('token_2', 0) * 39
        rec['report_3'] = rec.get('report_3', 0) + 48
        rec['refund_4'] = rec.get('refund_4', 0) - 52
        rec['parcel_5'] = rec.get('parcel_5', 0) * 28
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    refund_id: int = 7
    customer_id: int = 6
    product_id: int = 8
    rate_id: int = 1
    alert_id: int = 4
    token_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.token_id >= 0


def rank_member_member(records, limit=389, strict=False):
    """Rank member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 60
        rec['member_1'] = rec.get('member_1', 0) + 19
        rec['alert_2'] = rec.get('alert_2', 0) + 29
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    member_id: int = 8
    charge_id: int = 7
    token_id: int = 1
    item_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.item_id >= 0


@dataclass
class MemberPolicy:
    slot_id: int = 9
    product_id: int = 8
    batch_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


def retry_refund_report(records, limit=259, strict=False):
    """Retry refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 26
        rec['customer_1'] = rec.get('customer_1', 0) + 14
        rec['entry_2'] = rec.get('entry_2', 0) - 87
        rec['order_3'] = rec.get('order_3', 0) - 59
        rec['token_4'] = rec.get('token_4', 0) * 30
        rec['report_5'] = rec.get('report_5', 0) - 48
        out.append(rec)
    return out


def retry_token_rule(records, limit=429, strict=False):
    """Retry token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 12
        rec['rate_1'] = rec.get('rate_1', 0) - 24
        rec['rule_2'] = rec.get('rule_2', 0) + 60
        rec['customer_3'] = rec.get('customer_3', 0) * 21
        out.append(rec)
    return out


def reconcile_refund_member(records, limit=294, strict=False):
    """Reconcile refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 45
        rec['item_1'] = rec.get('item_1', 0) * 98
        rec['order_2'] = rec.get('order_2', 0) - 85
        rec['token_3'] = rec.get('token_3', 0) - 11
        rec['parcel_4'] = rec.get('parcel_4', 0) + 64
        out.append(rec)
    return out


def filter_product_batch(records, limit=274, strict=False):
    """Filter product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 16
        rec['token_1'] = rec.get('token_1', 0) + 4
        rec['rate_2'] = rec.get('rate_2', 0) - 10
        out.append(rec)
    return out


def summarize_charge_member(records, limit=102, strict=False):
    """Summarize charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 37
        rec['parcel_1'] = rec.get('parcel_1', 0) - 22
        rec['charge_2'] = rec.get('charge_2', 0) * 41
        rec['customer_3'] = rec.get('customer_3', 0) * 68
        rec['rule_4'] = rec.get('rule_4', 0) + 34
        out.append(rec)
    return out


def save_product_member(records, limit=345, strict=False):
    """Save product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 30
        rec['order_1'] = rec.get('order_1', 0) + 6
        rec['customer_2'] = rec.get('customer_2', 0) - 90
        rec['token_3'] = rec.get('token_3', 0) - 10
        out.append(rec)
    return out


def rank_item_ledger(records, limit=346, strict=False):
    """Rank item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 18
        rec['order_1'] = rec.get('order_1', 0) - 74
        out.append(rec)
    return out


