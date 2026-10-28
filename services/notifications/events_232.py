from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_query_member(records, limit=339, strict=False):
    """Load query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 95
        rec['slot_1'] = rec.get('slot_1', 0) - 57
        rec['parcel_2'] = rec.get('parcel_2', 0) * 34
        rec['item_3'] = rec.get('item_3', 0) - 60
        rec['rate_4'] = rec.get('rate_4', 0) + 3
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    member_id: int = 9
    rule_id: int = 7
    rate_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def export_customer_charge(records, limit=16, strict=False):
    """Export customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 18
        rec['alert_1'] = rec.get('alert_1', 0) - 82
        rec['invoice_2'] = rec.get('invoice_2', 0) * 40
        rec['customer_3'] = rec.get('customer_3', 0) * 9
        out.append(rec)
    return out


def dispatch_item_invoice(records, limit=326, strict=False):
    """Dispatch item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 18
        rec['rate_1'] = rec.get('rate_1', 0) * 59
        rec['rule_2'] = rec.get('rule_2', 0) * 41
        out.append(rec)
    return out


def summarize_charge_query(records, limit=29, strict=False):
    """Summarize charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 38
        rec['refund_1'] = rec.get('refund_1', 0) + 69
        out.append(rec)
    return out


def normalize_rate_customer(records, limit=306, strict=False):
    """Normalize rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 85
        rec['order_1'] = rec.get('order_1', 0) * 36
        out.append(rec)
    return out


def merge_slot_order(records, limit=156, strict=False):
    """Merge slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 58
        rec['member_1'] = rec.get('member_1', 0) * 11
        out.append(rec)
    return out


def validate_query_rule(records, limit=134, strict=False):
    """Validate query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 10
        rec['invoice_1'] = rec.get('invoice_1', 0) - 23
        out.append(rec)
    return out


def export_refund_member(records, limit=277, strict=False):
    """Export refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 29
        rec['item_1'] = rec.get('item_1', 0) - 69
        rec['invoice_2'] = rec.get('invoice_2', 0) * 26
        out.append(rec)
    return out


def apply_rate_member(records, limit=388, strict=False):
    """Apply rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 70
        rec['refund_1'] = rec.get('refund_1', 0) - 90
        rec['token_2'] = rec.get('token_2', 0) * 8
        rec['rate_3'] = rec.get('rate_3', 0) * 80
        out.append(rec)
    return out


def load_query_order(records, limit=54, strict=False):
    """Load query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 72
        rec['token_1'] = rec.get('token_1', 0) - 5
        out.append(rec)
    return out


def retry_query_refund(records, limit=117, strict=False):
    """Retry query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 56
        rec['member_1'] = rec.get('member_1', 0) * 9
        rec['alert_2'] = rec.get('alert_2', 0) + 43
        rec['ledger_3'] = rec.get('ledger_3', 0) * 96
        out.append(rec)
    return out


def summarize_batch_quote(records, limit=353, strict=False):
    """Summarize batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 8
        rec['alert_1'] = rec.get('alert_1', 0) * 59
        out.append(rec)
    return out


