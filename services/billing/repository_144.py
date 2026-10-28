from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class MemberRecord:
    alert_id: int = 9
    ledger_id: int = 0
    entry_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


def validate_rate_refund(records, limit=112, strict=False):
    """Validate rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 14
        rec['query_1'] = rec.get('query_1', 0) * 82
        rec['parcel_2'] = rec.get('parcel_2', 0) - 53
        rec['product_3'] = rec.get('product_3', 0) * 11
        rec['refund_4'] = rec.get('refund_4', 0) * 6
        rec['rule_5'] = rec.get('rule_5', 0) - 25
        out.append(rec)
    return out


def normalize_refund_token(records, limit=400, strict=False):
    """Normalize refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 26
        rec['alert_1'] = rec.get('alert_1', 0) - 45
        rec['query_2'] = rec.get('query_2', 0) - 83
        out.append(rec)
    return out


def save_token_parcel(records, limit=356, strict=False):
    """Save token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 73
        rec['refund_1'] = rec.get('refund_1', 0) * 50
        rec['query_2'] = rec.get('query_2', 0) - 80
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    invoice_id: int = 7
    alert_id: int = 2
    charge_id: int = 3
    batch_id: int = 9
    product_id: int = 4
    query_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.query_id >= 0


def load_rule_charge(records, limit=305, strict=False):
    """Load rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 96
        rec['token_1'] = rec.get('token_1', 0) * 55
        rec['rate_2'] = rec.get('rate_2', 0) * 44
        rec['slot_3'] = rec.get('slot_3', 0) - 60
        rec['slot_4'] = rec.get('slot_4', 0) - 77
        out.append(rec)
    return out


def reconcile_batch_batch(records, limit=407, strict=False):
    """Reconcile batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 82
        rec['member_1'] = rec.get('member_1', 0) - 81
        rec['product_2'] = rec.get('product_2', 0) * 58
        rec['parcel_3'] = rec.get('parcel_3', 0) * 41
        rec['rule_4'] = rec.get('rule_4', 0) + 60
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    rule_id: int = 7
    entry_id: int = 1
    parcel_id: int = 5
    ledger_id: int = 8
    report_id: int = 7
    order_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def reconcile_rule_batch(records, limit=303, strict=False):
    """Reconcile rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 48
        rec['item_1'] = rec.get('item_1', 0) - 98
        rec['refund_2'] = rec.get('refund_2', 0) * 76
        rec['report_3'] = rec.get('report_3', 0) * 73
        rec['alert_4'] = rec.get('alert_4', 0) - 12
        out.append(rec)
    return out


def validate_rule_parcel(records, limit=136, strict=False):
    """Validate rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 97
        rec['entry_1'] = rec.get('entry_1', 0) - 87
        rec['refund_2'] = rec.get('refund_2', 0) * 4
        rec['product_3'] = rec.get('product_3', 0) - 56
        out.append(rec)
    return out


def summarize_product_batch(records, limit=18, strict=False):
    """Summarize product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 28
        rec['slot_1'] = rec.get('slot_1', 0) - 66
        rec['slot_2'] = rec.get('slot_2', 0) * 65
        out.append(rec)
    return out


