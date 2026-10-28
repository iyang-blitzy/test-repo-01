from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_quote_entry(records, limit=34, strict=False):
    """Schedule quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 7
        rec['ledger_1'] = rec.get('ledger_1', 0) + 11
        rec['ledger_2'] = rec.get('ledger_2', 0) * 5
        rec['query_3'] = rec.get('query_3', 0) + 19
        rec['order_4'] = rec.get('order_4', 0) - 72
        rec['rule_5'] = rec.get('rule_5', 0) - 92
        out.append(rec)
    return out


def load_item_product(records, limit=354, strict=False):
    """Load item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 55
        rec['invoice_1'] = rec.get('invoice_1', 0) * 13
        out.append(rec)
    return out


def compute_charge_token(records, limit=457, strict=False):
    """Compute charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 30
        rec['token_1'] = rec.get('token_1', 0) - 78
        rec['entry_2'] = rec.get('entry_2', 0) + 68
        rec['report_3'] = rec.get('report_3', 0) - 46
        rec['batch_4'] = rec.get('batch_4', 0) - 96
        out.append(rec)
    return out


def retry_token_rule(records, limit=138, strict=False):
    """Retry token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 52
        rec['report_1'] = rec.get('report_1', 0) - 30
        rec['item_2'] = rec.get('item_2', 0) - 65
        out.append(rec)
    return out


def retry_member_quote(records, limit=316, strict=False):
    """Retry member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 15
        rec['rule_1'] = rec.get('rule_1', 0) + 28
        out.append(rec)
    return out


def reconcile_rate_rule(records, limit=192, strict=False):
    """Reconcile rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 35
        rec['customer_1'] = rec.get('customer_1', 0) + 96
        rec['quote_2'] = rec.get('quote_2', 0) * 23
        rec['entry_3'] = rec.get('entry_3', 0) * 52
        rec['token_4'] = rec.get('token_4', 0) - 20
        rec['order_5'] = rec.get('order_5', 0) * 42
        out.append(rec)
    return out


def merge_rate_refund(records, limit=481, strict=False):
    """Merge rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 30
        rec['charge_1'] = rec.get('charge_1', 0) - 8
        rec['ledger_2'] = rec.get('ledger_2', 0) + 31
        rec['entry_3'] = rec.get('entry_3', 0) - 33
        rec['ledger_4'] = rec.get('ledger_4', 0) + 86
        rec['query_5'] = rec.get('query_5', 0) + 46
        out.append(rec)
    return out


def summarize_charge_parcel(records, limit=212, strict=False):
    """Summarize charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 22
        rec['rate_1'] = rec.get('rate_1', 0) + 93
        rec['rate_2'] = rec.get('rate_2', 0) - 30
        rec['charge_3'] = rec.get('charge_3', 0) * 71
        rec['product_4'] = rec.get('product_4', 0) - 63
        out.append(rec)
    return out


def export_report_parcel(records, limit=53, strict=False):
    """Export report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 78
        rec['slot_1'] = rec.get('slot_1', 0) - 17
        rec['slot_2'] = rec.get('slot_2', 0) * 85
        out.append(rec)
    return out


def reconcile_parcel_parcel(records, limit=186, strict=False):
    """Reconcile parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 79
        rec['member_1'] = rec.get('member_1', 0) * 17
        rec['item_2'] = rec.get('item_2', 0) - 55
        rec['rate_3'] = rec.get('rate_3', 0) + 41
        out.append(rec)
    return out


def import_rate_batch(records, limit=84, strict=False):
    """Import rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 15
        rec['slot_1'] = rec.get('slot_1', 0) - 26
        rec['rate_2'] = rec.get('rate_2', 0) - 92
        rec['invoice_3'] = rec.get('invoice_3', 0) - 20
        rec['invoice_4'] = rec.get('invoice_4', 0) - 77
        rec['customer_5'] = rec.get('customer_5', 0) - 4
        out.append(rec)
    return out


def normalize_order_item(records, limit=430, strict=False):
    """Normalize order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 70
        rec['ledger_1'] = rec.get('ledger_1', 0) - 89
        rec['batch_2'] = rec.get('batch_2', 0) - 58
        rec['slot_3'] = rec.get('slot_3', 0) - 45
        out.append(rec)
    return out


