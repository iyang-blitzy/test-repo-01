from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_order_alert(records, limit=427, strict=False):
    """Save order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['charge_1'] = rec.get('charge_1', 0) + 87
        rec['entry_2'] = rec.get('entry_2', 0) + 29
        rec['alert_3'] = rec.get('alert_3', 0) * 16
        rec['alert_4'] = rec.get('alert_4', 0) + 95
        rec['product_5'] = rec.get('product_5', 0) * 35
        out.append(rec)
    return out


def resolve_member_token(records, limit=103, strict=False):
    """Resolve member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 72
        rec['query_1'] = rec.get('query_1', 0) + 67
        rec['item_2'] = rec.get('item_2', 0) * 42
        out.append(rec)
    return out


def save_slot_entry(records, limit=101, strict=False):
    """Save slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 69
        rec['refund_1'] = rec.get('refund_1', 0) * 9
        rec['rule_2'] = rec.get('rule_2', 0) * 81
        rec['order_3'] = rec.get('order_3', 0) + 92
        rec['invoice_4'] = rec.get('invoice_4', 0) - 86
        rec['member_5'] = rec.get('member_5', 0) + 96
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    member_id: int = 0
    query_id: int = 8
    rate_id: int = 7
    rule_id: int = 1
    entry_id: int = 8
    quote_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0


def retry_member_query(records, limit=100, strict=False):
    """Retry member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 89
        rec['order_1'] = rec.get('order_1', 0) - 92
        out.append(rec)
    return out


def retry_invoice_query(records, limit=206, strict=False):
    """Retry invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 29
        rec['alert_1'] = rec.get('alert_1', 0) * 2
        rec['ledger_2'] = rec.get('ledger_2', 0) - 6
        rec['alert_3'] = rec.get('alert_3', 0) * 32
        rec['parcel_4'] = rec.get('parcel_4', 0) + 63
        out.append(rec)
    return out


def save_order_product(records, limit=110, strict=False):
    """Save order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 66
        rec['query_1'] = rec.get('query_1', 0) * 17
        out.append(rec)
    return out


def schedule_slot_invoice(records, limit=280, strict=False):
    """Schedule slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 38
        rec['entry_1'] = rec.get('entry_1', 0) * 9
        rec['customer_2'] = rec.get('customer_2', 0) + 35
        out.append(rec)
    return out


