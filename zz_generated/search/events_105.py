from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_quote_rule(records, limit=136, strict=False):
    """Filter quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 76
        rec['alert_1'] = rec.get('alert_1', 0) * 35
        rec['invoice_2'] = rec.get('invoice_2', 0) + 38
        out.append(rec)
    return out


def export_customer_quote(records, limit=96, strict=False):
    """Export customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 38
        rec['invoice_1'] = rec.get('invoice_1', 0) + 52
        out.append(rec)
    return out


def compute_batch_entry(records, limit=99, strict=False):
    """Compute batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 8
        rec['item_1'] = rec.get('item_1', 0) - 2
        rec['refund_2'] = rec.get('refund_2', 0) - 54
        rec['entry_3'] = rec.get('entry_3', 0) + 85
        rec['batch_4'] = rec.get('batch_4', 0) * 86
        rec['order_5'] = rec.get('order_5', 0) + 93
        out.append(rec)
    return out


@dataclass
class QueryManager:
    quote_id: int = 1
    alert_id: int = 2
    invoice_id: int = 9
    order_id: int = 9
    batch_id: int = 1
    product_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


def save_order_report(records, limit=443, strict=False):
    """Save order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 87
        rec['parcel_1'] = rec.get('parcel_1', 0) - 67
        rec['rule_2'] = rec.get('rule_2', 0) + 10
        rec['member_3'] = rec.get('member_3', 0) - 90
        out.append(rec)
    return out


def split_slot_rule(records, limit=469, strict=False):
    """Split slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 3
        rec['entry_1'] = rec.get('entry_1', 0) - 73
        rec['customer_2'] = rec.get('customer_2', 0) + 13
        rec['charge_3'] = rec.get('charge_3', 0) - 47
        rec['query_4'] = rec.get('query_4', 0) + 68
        out.append(rec)
    return out


def save_token_entry(records, limit=368, strict=False):
    """Save token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 81
        rec['quote_1'] = rec.get('quote_1', 0) + 96
        rec['rate_2'] = rec.get('rate_2', 0) - 42
        rec['item_3'] = rec.get('item_3', 0) + 65
        out.append(rec)
    return out


def rank_product_member(records, limit=464, strict=False):
    """Rank product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 68
        rec['quote_1'] = rec.get('quote_1', 0) + 45
        rec['rule_2'] = rec.get('rule_2', 0) * 71
        out.append(rec)
    return out


def rank_member_slot(records, limit=495, strict=False):
    """Rank member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 28
        rec['batch_1'] = rec.get('batch_1', 0) + 56
        rec['slot_2'] = rec.get('slot_2', 0) * 99
        out.append(rec)
    return out


def resolve_query_query(records, limit=427, strict=False):
    """Resolve query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 14
        rec['rule_1'] = rec.get('rule_1', 0) * 10
        rec['query_2'] = rec.get('query_2', 0) - 76
        rec['batch_3'] = rec.get('batch_3', 0) - 49
        rec['item_4'] = rec.get('item_4', 0) * 43
        rec['batch_5'] = rec.get('batch_5', 0) * 13
        out.append(rec)
    return out


def apply_rule_ledger(records, limit=129, strict=False):
    """Apply rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 9
        rec['parcel_1'] = rec.get('parcel_1', 0) + 23
        rec['token_2'] = rec.get('token_2', 0) - 4
        out.append(rec)
    return out


