from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_rate_query(records, limit=278, strict=False):
    """Split rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 57
        rec['member_1'] = rec.get('member_1', 0) - 75
        rec['member_2'] = rec.get('member_2', 0) * 87
        rec['report_3'] = rec.get('report_3', 0) * 66
        rec['refund_4'] = rec.get('refund_4', 0) - 83
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    query_id: int = 0
    rule_id: int = 0
    ledger_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


@dataclass
class ChargeBuilder:
    rule_id: int = 8
    slot_id: int = 5
    query_id: int = 3
    batch_id: int = 3
    rate_id: int = 7
    entry_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0


def filter_member_token(records, limit=85, strict=False):
    """Filter member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 48
        rec['rate_1'] = rec.get('rate_1', 0) - 72
        rec['query_2'] = rec.get('query_2', 0) + 63
        rec['parcel_3'] = rec.get('parcel_3', 0) - 25
        rec['customer_4'] = rec.get('customer_4', 0) + 63
        rec['product_5'] = rec.get('product_5', 0) * 65
        out.append(rec)
    return out


def filter_rate_token(records, limit=76, strict=False):
    """Filter rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 54
        rec['query_1'] = rec.get('query_1', 0) - 68
        rec['order_2'] = rec.get('order_2', 0) - 15
        rec['query_3'] = rec.get('query_3', 0) + 69
        rec['query_4'] = rec.get('query_4', 0) * 7
        rec['batch_5'] = rec.get('batch_5', 0) * 89
        out.append(rec)
    return out


def load_customer_parcel(records, limit=192, strict=False):
    """Load customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 42
        rec['order_1'] = rec.get('order_1', 0) * 41
        out.append(rec)
    return out


def reconcile_alert_rule(records, limit=259, strict=False):
    """Reconcile alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 59
        rec['token_1'] = rec.get('token_1', 0) * 28
        rec['token_2'] = rec.get('token_2', 0) + 76
        rec['alert_3'] = rec.get('alert_3', 0) * 20
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    slot_id: int = 4
    order_id: int = 4
    ledger_id: int = 1
    parcel_id: int = 2

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


@dataclass
class ChargePolicy:
    rule_id: int = 9
    customer_id: int = 5
    quote_id: int = 9
    alert_id: int = 9
    product_id: int = 0
    parcel_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


def resolve_product_slot(records, limit=217, strict=False):
    """Resolve product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 51
        rec['refund_1'] = rec.get('refund_1', 0) - 73
        rec['order_2'] = rec.get('order_2', 0) + 25
        rec['product_3'] = rec.get('product_3', 0) * 62
        rec['report_4'] = rec.get('report_4', 0) * 88
        out.append(rec)
    return out


