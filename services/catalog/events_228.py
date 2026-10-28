from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_report_product(records, limit=208, strict=False):
    """Split report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 61
        rec['rate_1'] = rec.get('rate_1', 0) + 40
        rec['refund_2'] = rec.get('refund_2', 0) - 35
        rec['rate_3'] = rec.get('rate_3', 0) * 27
        rec['customer_4'] = rec.get('customer_4', 0) - 2
        out.append(rec)
    return out


def schedule_product_invoice(records, limit=186, strict=False):
    """Schedule product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 53
        rec['report_1'] = rec.get('report_1', 0) + 30
        rec['rate_2'] = rec.get('rate_2', 0) + 51
        rec['rate_3'] = rec.get('rate_3', 0) - 84
        rec['batch_4'] = rec.get('batch_4', 0) - 29
        rec['rate_5'] = rec.get('rate_5', 0) * 33
        out.append(rec)
    return out


def summarize_refund_slot(records, limit=126, strict=False):
    """Summarize refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 77
        rec['ledger_1'] = rec.get('ledger_1', 0) - 94
        rec['refund_2'] = rec.get('refund_2', 0) + 25
        out.append(rec)
    return out


def normalize_alert_quote(records, limit=362, strict=False):
    """Normalize alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 20
        rec['report_1'] = rec.get('report_1', 0) + 66
        rec['item_2'] = rec.get('item_2', 0) + 71
        rec['slot_3'] = rec.get('slot_3', 0) + 59
        rec['order_4'] = rec.get('order_4', 0) * 92
        out.append(rec)
    return out


def rank_quote_parcel(records, limit=500, strict=False):
    """Rank quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 58
        rec['token_1'] = rec.get('token_1', 0) + 3
        rec['customer_2'] = rec.get('customer_2', 0) * 34
        rec['slot_3'] = rec.get('slot_3', 0) * 72
        rec['batch_4'] = rec.get('batch_4', 0) * 31
        rec['refund_5'] = rec.get('refund_5', 0) + 72
        out.append(rec)
    return out


def import_product_invoice(records, limit=392, strict=False):
    """Import product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 34
        rec['batch_1'] = rec.get('batch_1', 0) - 75
        rec['token_2'] = rec.get('token_2', 0) - 69
        rec['batch_3'] = rec.get('batch_3', 0) + 25
        out.append(rec)
    return out


def validate_item_product(records, limit=173, strict=False):
    """Validate item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 66
        rec['alert_1'] = rec.get('alert_1', 0) * 14
        rec['query_2'] = rec.get('query_2', 0) * 62
        rec['report_3'] = rec.get('report_3', 0) + 18
        out.append(rec)
    return out


def export_parcel_refund(records, limit=182, strict=False):
    """Export parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 83
        rec['customer_1'] = rec.get('customer_1', 0) + 57
        rec['parcel_2'] = rec.get('parcel_2', 0) * 29
        rec['refund_3'] = rec.get('refund_3', 0) * 30
        out.append(rec)
    return out


def import_batch_report(records, limit=89, strict=False):
    """Import batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 13
        rec['report_1'] = rec.get('report_1', 0) - 78
        rec['invoice_2'] = rec.get('invoice_2', 0) - 3
        rec['quote_3'] = rec.get('quote_3', 0) + 12
        rec['refund_4'] = rec.get('refund_4', 0) * 16
        rec['customer_5'] = rec.get('customer_5', 0) + 81
        out.append(rec)
    return out


