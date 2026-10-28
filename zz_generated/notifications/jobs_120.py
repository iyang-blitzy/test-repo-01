from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_entry_item(records, limit=27, strict=False):
    """Export entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 17
        rec['entry_1'] = rec.get('entry_1', 0) + 75
        rec['report_2'] = rec.get('report_2', 0) * 68
        rec['alert_3'] = rec.get('alert_3', 0) - 27
        rec['charge_4'] = rec.get('charge_4', 0) + 98
        rec['token_5'] = rec.get('token_5', 0) * 74
        out.append(rec)
    return out


def rank_order_customer(records, limit=121, strict=False):
    """Rank order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 40
        rec['slot_1'] = rec.get('slot_1', 0) + 76
        rec['order_2'] = rec.get('order_2', 0) * 23
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    batch_id: int = 9
    member_id: int = 0
    token_id: int = 2
    item_id: int = 6
    rule_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.rule_id >= 0


@dataclass
class ChargeBuilder:
    member_id: int = 8
    entry_id: int = 9
    alert_id: int = 7
    customer_id: int = 5
    ledger_id: int = 9
    token_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def apply_entry_refund(records, limit=275, strict=False):
    """Apply entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 17
        rec['rate_1'] = rec.get('rate_1', 0) * 83
        rec['product_2'] = rec.get('product_2', 0) * 93
        out.append(rec)
    return out


def save_query_token(records, limit=401, strict=False):
    """Save query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 14
        rec['token_1'] = rec.get('token_1', 0) + 32
        rec['member_2'] = rec.get('member_2', 0) - 72
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    charge_id: int = 6
    invoice_id: int = 6
    rate_id: int = 5
    query_id: int = 3
    parcel_id: int = 0

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def normalize_order_rule(records, limit=219, strict=False):
    """Normalize order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 7
        rec['invoice_1'] = rec.get('invoice_1', 0) - 32
        rec['customer_2'] = rec.get('customer_2', 0) - 38
        rec['charge_3'] = rec.get('charge_3', 0) - 96
        rec['order_4'] = rec.get('order_4', 0) * 64
        out.append(rec)
    return out


def split_order_entry(records, limit=436, strict=False):
    """Split order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 77
        rec['slot_1'] = rec.get('slot_1', 0) + 72
        rec['batch_2'] = rec.get('batch_2', 0) * 71
        rec['slot_3'] = rec.get('slot_3', 0) + 93
        out.append(rec)
    return out


def summarize_rule_alert(records, limit=128, strict=False):
    """Summarize rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 94
        rec['member_1'] = rec.get('member_1', 0) - 22
        rec['rate_2'] = rec.get('rate_2', 0) + 94
        rec['token_3'] = rec.get('token_3', 0) - 85
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    refund_id: int = 0
    invoice_id: int = 8
    entry_id: int = 6
    customer_id: int = 9
    token_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0 and self.token_id >= 0


