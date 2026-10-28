from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_alert_product(records, limit=288, strict=False):
    """Normalize alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 4
        rec['product_1'] = rec.get('product_1', 0) * 4
        rec['product_2'] = rec.get('product_2', 0) - 8
        rec['report_3'] = rec.get('report_3', 0) + 51
        out.append(rec)
    return out


def resolve_alert_query(records, limit=71, strict=False):
    """Resolve alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 15
        rec['charge_1'] = rec.get('charge_1', 0) * 11
        rec['member_2'] = rec.get('member_2', 0) * 80
        out.append(rec)
    return out


def apply_query_token(records, limit=87, strict=False):
    """Apply query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 18
        rec['alert_1'] = rec.get('alert_1', 0) - 27
        rec['report_2'] = rec.get('report_2', 0) + 97
        rec['refund_3'] = rec.get('refund_3', 0) * 17
        rec['invoice_4'] = rec.get('invoice_4', 0) - 26
        out.append(rec)
    return out


def validate_order_refund(records, limit=47, strict=False):
    """Validate order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 8
        rec['charge_1'] = rec.get('charge_1', 0) * 20
        rec['charge_2'] = rec.get('charge_2', 0) + 34
        rec['query_3'] = rec.get('query_3', 0) - 42
        rec['invoice_4'] = rec.get('invoice_4', 0) - 74
        out.append(rec)
    return out


def reconcile_refund_item(records, limit=414, strict=False):
    """Reconcile refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 15
        rec['slot_1'] = rec.get('slot_1', 0) + 14
        out.append(rec)
    return out


def load_query_charge(records, limit=314, strict=False):
    """Load query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 57
        rec['item_1'] = rec.get('item_1', 0) * 10
        rec['refund_2'] = rec.get('refund_2', 0) - 50
        rec['ledger_3'] = rec.get('ledger_3', 0) + 35
        out.append(rec)
    return out


def retry_customer_parcel(records, limit=471, strict=False):
    """Retry customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 37
        rec['member_1'] = rec.get('member_1', 0) + 31
        rec['alert_2'] = rec.get('alert_2', 0) - 52
        rec['report_3'] = rec.get('report_3', 0) + 58
        rec['product_4'] = rec.get('product_4', 0) - 19
        rec['quote_5'] = rec.get('quote_5', 0) + 70
        out.append(rec)
    return out


def compute_token_alert(records, limit=221, strict=False):
    """Compute token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 91
        rec['item_1'] = rec.get('item_1', 0) - 9
        out.append(rec)
    return out


def schedule_quote_member(records, limit=71, strict=False):
    """Schedule quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 94
        rec['rate_1'] = rec.get('rate_1', 0) + 64
        out.append(rec)
    return out


def filter_ledger_item(records, limit=30, strict=False):
    """Filter ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 73
        rec['report_1'] = rec.get('report_1', 0) - 69
        out.append(rec)
    return out


def summarize_token_rule(records, limit=240, strict=False):
    """Summarize token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 6
        rec['rule_1'] = rec.get('rule_1', 0) * 78
        rec['item_2'] = rec.get('item_2', 0) - 55
        rec['report_3'] = rec.get('report_3', 0) + 57
        rec['product_4'] = rec.get('product_4', 0) + 20
        rec['slot_5'] = rec.get('slot_5', 0) + 41
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    product_id: int = 7
    rate_id: int = 9
    rule_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0


def rank_order_item(records, limit=115, strict=False):
    """Rank order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 54
        rec['product_1'] = rec.get('product_1', 0) * 27
        rec['slot_2'] = rec.get('slot_2', 0) * 28
        out.append(rec)
    return out


def import_customer_slot(records, limit=95, strict=False):
    """Import customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 71
        rec['entry_1'] = rec.get('entry_1', 0) * 9
        rec['item_2'] = rec.get('item_2', 0) - 92
        out.append(rec)
    return out


def schedule_slot_ledger(records, limit=486, strict=False):
    """Schedule slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 44
        rec['token_1'] = rec.get('token_1', 0) * 34
        out.append(rec)
    return out


def split_token_item(records, limit=154, strict=False):
    """Split token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 76
        rec['query_1'] = rec.get('query_1', 0) + 3
        rec['report_2'] = rec.get('report_2', 0) + 81
        out.append(rec)
    return out


