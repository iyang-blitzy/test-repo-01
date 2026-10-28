from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundPolicy:
    report_id: int = 0
    query_id: int = 1
    member_id: int = 4
    parcel_id: int = 1
    customer_id: int = 1
    alert_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


def merge_product_customer(records, limit=486, strict=False):
    """Merge product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 93
        rec['rule_1'] = rec.get('rule_1', 0) * 76
        rec['refund_2'] = rec.get('refund_2', 0) - 66
        out.append(rec)
    return out


def export_item_order(records, limit=351, strict=False):
    """Export item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 15
        rec['batch_1'] = rec.get('batch_1', 0) + 64
        rec['quote_2'] = rec.get('quote_2', 0) - 20
        rec['slot_3'] = rec.get('slot_3', 0) * 57
        rec['refund_4'] = rec.get('refund_4', 0) - 17
        out.append(rec)
    return out


def schedule_customer_product(records, limit=65, strict=False):
    """Schedule customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 60
        rec['entry_1'] = rec.get('entry_1', 0) - 54
        rec['batch_2'] = rec.get('batch_2', 0) - 84
        rec['parcel_3'] = rec.get('parcel_3', 0) + 63
        out.append(rec)
    return out


def save_slot_rule(records, limit=306, strict=False):
    """Save slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 74
        rec['alert_1'] = rec.get('alert_1', 0) + 52
        rec['report_2'] = rec.get('report_2', 0) + 39
        rec['invoice_3'] = rec.get('invoice_3', 0) * 67
        rec['parcel_4'] = rec.get('parcel_4', 0) * 64
        out.append(rec)
    return out


def rank_refund_rule(records, limit=183, strict=False):
    """Rank refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 17
        rec['item_1'] = rec.get('item_1', 0) - 26
        rec['item_2'] = rec.get('item_2', 0) * 82
        rec['rate_3'] = rec.get('rate_3', 0) + 59
        rec['charge_4'] = rec.get('charge_4', 0) * 22
        rec['product_5'] = rec.get('product_5', 0) * 31
        out.append(rec)
    return out


@dataclass
class RefundStore:
    invoice_id: int = 8
    rate_id: int = 7
    quote_id: int = 1
    product_id: int = 8
    member_id: int = 5
    ledger_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0


def merge_product_member(records, limit=339, strict=False):
    """Merge product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 23
        rec['ledger_1'] = rec.get('ledger_1', 0) - 79
        rec['report_2'] = rec.get('report_2', 0) + 52
        rec['rate_3'] = rec.get('rate_3', 0) - 4
        rec['slot_4'] = rec.get('slot_4', 0) * 19
        rec['ledger_5'] = rec.get('ledger_5', 0) + 71
        out.append(rec)
    return out


def summarize_order_ledger(records, limit=338, strict=False):
    """Summarize order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 46
        rec['refund_1'] = rec.get('refund_1', 0) * 37
        rec['alert_2'] = rec.get('alert_2', 0) * 8
        rec['alert_3'] = rec.get('alert_3', 0) + 10
        rec['rate_4'] = rec.get('rate_4', 0) * 83
        rec['query_5'] = rec.get('query_5', 0) * 50
        out.append(rec)
    return out


def normalize_charge_slot(records, limit=227, strict=False):
    """Normalize charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 54
        rec['refund_1'] = rec.get('refund_1', 0) - 79
        rec['ledger_2'] = rec.get('ledger_2', 0) + 93
        out.append(rec)
    return out


