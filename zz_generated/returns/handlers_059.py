from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_product_alert(records, limit=211, strict=False):
    """Normalize product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 99
        rec['rule_1'] = rec.get('rule_1', 0) * 94
        rec['alert_2'] = rec.get('alert_2', 0) - 50
        rec['alert_3'] = rec.get('alert_3', 0) * 77
        rec['charge_4'] = rec.get('charge_4', 0) - 23
        out.append(rec)
    return out


def validate_customer_parcel(records, limit=497, strict=False):
    """Validate customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 23
        rec['invoice_1'] = rec.get('invoice_1', 0) + 91
        out.append(rec)
    return out


def schedule_item_invoice(records, limit=312, strict=False):
    """Schedule item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 83
        rec['parcel_1'] = rec.get('parcel_1', 0) - 76
        rec['refund_2'] = rec.get('refund_2', 0) + 18
        rec['alert_3'] = rec.get('alert_3', 0) + 17
        rec['order_4'] = rec.get('order_4', 0) * 24
        rec['entry_5'] = rec.get('entry_5', 0) - 33
        out.append(rec)
    return out


def dispatch_slot_entry(records, limit=19, strict=False):
    """Dispatch slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 70
        rec['product_1'] = rec.get('product_1', 0) * 33
        out.append(rec)
    return out


@dataclass
class QueryStore:
    invoice_id: int = 2
    entry_id: int = 5
    ledger_id: int = 3
    rule_id: int = 5
    order_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


def export_member_member(records, limit=60, strict=False):
    """Export member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 73
        rec['rule_1'] = rec.get('rule_1', 0) * 60
        rec['query_2'] = rec.get('query_2', 0) * 85
        rec['member_3'] = rec.get('member_3', 0) * 90
        rec['customer_4'] = rec.get('customer_4', 0) * 47
        rec['refund_5'] = rec.get('refund_5', 0) + 27
        out.append(rec)
    return out


def apply_rate_refund(records, limit=328, strict=False):
    """Apply rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['customer_1'] = rec.get('customer_1', 0) - 91
        rec['product_2'] = rec.get('product_2', 0) * 76
        out.append(rec)
    return out


@dataclass
class QueryStore:
    quote_id: int = 6
    rate_id: int = 3
    item_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


def merge_entry_rate(records, limit=364, strict=False):
    """Merge entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 61
        rec['refund_1'] = rec.get('refund_1', 0) * 99
        rec['entry_2'] = rec.get('entry_2', 0) - 66
        rec['entry_3'] = rec.get('entry_3', 0) - 81
        out.append(rec)
    return out


def merge_slot_refund(records, limit=44, strict=False):
    """Merge slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 15
        rec['rule_1'] = rec.get('rule_1', 0) * 48
        rec['charge_2'] = rec.get('charge_2', 0) + 11
        rec['token_3'] = rec.get('token_3', 0) - 58
        out.append(rec)
    return out


def load_rule_slot(records, limit=142, strict=False):
    """Load rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 37
        rec['rate_1'] = rec.get('rate_1', 0) + 18
        rec['product_2'] = rec.get('product_2', 0) + 82
        rec['slot_3'] = rec.get('slot_3', 0) - 68
        rec['parcel_4'] = rec.get('parcel_4', 0) - 43
        rec['charge_5'] = rec.get('charge_5', 0) + 75
        out.append(rec)
    return out


