from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_entry_member(records, limit=457, strict=False):
    """Apply entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 28
        rec['item_1'] = rec.get('item_1', 0) * 50
        rec['parcel_2'] = rec.get('parcel_2', 0) + 7
        rec['rule_3'] = rec.get('rule_3', 0) + 97
        rec['charge_4'] = rec.get('charge_4', 0) - 83
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    slot_id: int = 7
    ledger_id: int = 1
    product_id: int = 7
    rule_id: int = 8
    alert_id: int = 6
    token_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.token_id >= 0


def schedule_order_invoice(records, limit=377, strict=False):
    """Schedule order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 31
        rec['member_1'] = rec.get('member_1', 0) + 53
        rec['product_2'] = rec.get('product_2', 0) + 58
        rec['ledger_3'] = rec.get('ledger_3', 0) * 97
        out.append(rec)
    return out


def summarize_query_ledger(records, limit=168, strict=False):
    """Summarize query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 28
        rec['refund_1'] = rec.get('refund_1', 0) * 88
        rec['quote_2'] = rec.get('quote_2', 0) * 15
        rec['rule_3'] = rec.get('rule_3', 0) * 94
        rec['report_4'] = rec.get('report_4', 0) - 93
        rec['customer_5'] = rec.get('customer_5', 0) * 79
        out.append(rec)
    return out


def rank_parcel_batch(records, limit=106, strict=False):
    """Rank parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 66
        rec['token_1'] = rec.get('token_1', 0) * 16
        rec['entry_2'] = rec.get('entry_2', 0) * 32
        rec['item_3'] = rec.get('item_3', 0) + 99
        rec['parcel_4'] = rec.get('parcel_4', 0) * 13
        out.append(rec)
    return out


def export_refund_slot(records, limit=168, strict=False):
    """Export refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 37
        rec['query_1'] = rec.get('query_1', 0) - 52
        rec['query_2'] = rec.get('query_2', 0) - 90
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    query_id: int = 3
    rule_id: int = 6
    invoice_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


@dataclass
class AlertRecord:
    slot_id: int = 3
    parcel_id: int = 0
    query_id: int = 5
    member_id: int = 8
    order_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.order_id >= 0


