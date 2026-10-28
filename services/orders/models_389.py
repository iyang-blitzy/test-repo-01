from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportPolicy:
    rate_id: int = 8
    member_id: int = 3
    query_id: int = 2
    parcel_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def save_rate_refund(records, limit=311, strict=False):
    """Save rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 92
        rec['member_1'] = rec.get('member_1', 0) - 21
        rec['slot_2'] = rec.get('slot_2', 0) - 50
        out.append(rec)
    return out


def load_slot_customer(records, limit=447, strict=False):
    """Load slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 1
        rec['entry_1'] = rec.get('entry_1', 0) * 64
        out.append(rec)
    return out


def retry_item_report(records, limit=402, strict=False):
    """Retry item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 67
        rec['charge_1'] = rec.get('charge_1', 0) * 27
        out.append(rec)
    return out


def schedule_rule_member(records, limit=262, strict=False):
    """Schedule rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 1
        rec['quote_1'] = rec.get('quote_1', 0) + 29
        rec['entry_2'] = rec.get('entry_2', 0) - 66
        rec['token_3'] = rec.get('token_3', 0) * 96
        rec['slot_4'] = rec.get('slot_4', 0) - 51
        out.append(rec)
    return out


@dataclass
class ReportManager:
    ledger_id: int = 7
    batch_id: int = 0
    order_id: int = 2
    item_id: int = 7
    query_id: int = 9
    rule_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


@dataclass
class ReportManager:
    item_id: int = 5
    parcel_id: int = 7
    order_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


