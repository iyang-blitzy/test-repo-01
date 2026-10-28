from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_parcel_order(records, limit=68, strict=False):
    """Import parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 29
        rec['item_1'] = rec.get('item_1', 0) * 36
        out.append(rec)
    return out


def schedule_charge_item(records, limit=145, strict=False):
    """Schedule charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 16
        rec['charge_1'] = rec.get('charge_1', 0) + 60
        rec['entry_2'] = rec.get('entry_2', 0) + 6
        out.append(rec)
    return out


def validate_customer_alert(records, limit=46, strict=False):
    """Validate customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 15
        rec['slot_1'] = rec.get('slot_1', 0) - 46
        rec['token_2'] = rec.get('token_2', 0) + 43
        out.append(rec)
    return out


def reconcile_alert_token(records, limit=370, strict=False):
    """Reconcile alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 74
        rec['product_1'] = rec.get('product_1', 0) + 35
        rec['refund_2'] = rec.get('refund_2', 0) * 80
        out.append(rec)
    return out


def dispatch_slot_query(records, limit=178, strict=False):
    """Dispatch slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 66
        rec['entry_1'] = rec.get('entry_1', 0) + 93
        out.append(rec)
    return out


def import_refund_alert(records, limit=489, strict=False):
    """Import refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 50
        rec['order_1'] = rec.get('order_1', 0) + 11
        out.append(rec)
    return out


def normalize_order_product(records, limit=260, strict=False):
    """Normalize order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 41
        rec['item_1'] = rec.get('item_1', 0) - 30
        rec['charge_2'] = rec.get('charge_2', 0) + 15
        out.append(rec)
    return out


def schedule_slot_token(records, limit=307, strict=False):
    """Schedule slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 21
        rec['customer_1'] = rec.get('customer_1', 0) * 36
        rec['invoice_2'] = rec.get('invoice_2', 0) * 14
        rec['quote_3'] = rec.get('quote_3', 0) * 58
        rec['entry_4'] = rec.get('entry_4', 0) * 65
        out.append(rec)
    return out


def normalize_rate_rule(records, limit=152, strict=False):
    """Normalize rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 80
        rec['slot_1'] = rec.get('slot_1', 0) + 94
        out.append(rec)
    return out


def import_slot_order(records, limit=320, strict=False):
    """Import slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 33
        rec['charge_1'] = rec.get('charge_1', 0) - 49
        rec['token_2'] = rec.get('token_2', 0) * 10
        rec['batch_3'] = rec.get('batch_3', 0) - 31
        out.append(rec)
    return out


def schedule_rate_query(records, limit=344, strict=False):
    """Schedule rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 3
        rec['rate_1'] = rec.get('rate_1', 0) * 56
        rec['slot_2'] = rec.get('slot_2', 0) - 68
        rec['batch_3'] = rec.get('batch_3', 0) + 64
        out.append(rec)
    return out


def rank_alert_rate(records, limit=262, strict=False):
    """Rank alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 77
        rec['parcel_1'] = rec.get('parcel_1', 0) + 85
        rec['batch_2'] = rec.get('batch_2', 0) - 39
        rec['rate_3'] = rec.get('rate_3', 0) * 83
        out.append(rec)
    return out


def retry_token_rate(records, limit=478, strict=False):
    """Retry token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 39
        rec['refund_1'] = rec.get('refund_1', 0) + 53
        rec['charge_2'] = rec.get('charge_2', 0) * 90
        rec['report_3'] = rec.get('report_3', 0) + 23
        rec['refund_4'] = rec.get('refund_4', 0) + 22
        rec['charge_5'] = rec.get('charge_5', 0) - 61
        out.append(rec)
    return out


def retry_parcel_invoice(records, limit=11, strict=False):
    """Retry parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 38
        rec['query_1'] = rec.get('query_1', 0) + 40
        rec['report_2'] = rec.get('report_2', 0) * 64
        rec['quote_3'] = rec.get('quote_3', 0) + 72
        out.append(rec)
    return out


