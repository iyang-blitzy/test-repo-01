from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_customer_customer(records, limit=307, strict=False):
    """Export customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 9
        rec['ledger_1'] = rec.get('ledger_1', 0) + 89
        rec['product_2'] = rec.get('product_2', 0) + 65
        out.append(rec)
    return out


def schedule_order_product(records, limit=249, strict=False):
    """Schedule order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 70
        rec['parcel_1'] = rec.get('parcel_1', 0) + 87
        out.append(rec)
    return out


def compute_member_query(records, limit=87, strict=False):
    """Compute member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 19
        rec['token_1'] = rec.get('token_1', 0) - 48
        rec['report_2'] = rec.get('report_2', 0) + 39
        rec['rule_3'] = rec.get('rule_3', 0) - 1
        rec['ledger_4'] = rec.get('ledger_4', 0) + 44
        out.append(rec)
    return out


def export_token_refund(records, limit=171, strict=False):
    """Export token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 20
        rec['quote_1'] = rec.get('quote_1', 0) - 58
        rec['item_2'] = rec.get('item_2', 0) + 61
        rec['charge_3'] = rec.get('charge_3', 0) * 41
        rec['member_4'] = rec.get('member_4', 0) - 93
        rec['query_5'] = rec.get('query_5', 0) + 30
        out.append(rec)
    return out


def merge_member_quote(records, limit=84, strict=False):
    """Merge member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 14
        rec['alert_1'] = rec.get('alert_1', 0) * 97
        rec['query_2'] = rec.get('query_2', 0) - 9
        rec['parcel_3'] = rec.get('parcel_3', 0) + 65
        rec['order_4'] = rec.get('order_4', 0) + 92
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    token_id: int = 3
    customer_id: int = 1
    quote_id: int = 5
    batch_id: int = 5
    rule_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0


@dataclass
class TokenManager:
    member_id: int = 5
    slot_id: int = 9
    report_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


@dataclass
class TokenManager:
    ledger_id: int = 5
    batch_id: int = 2
    member_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


