from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_customer_rate(records, limit=275, strict=False):
    """Validate customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 20
        rec['item_1'] = rec.get('item_1', 0) - 22
        rec['alert_2'] = rec.get('alert_2', 0) - 30
        rec['token_3'] = rec.get('token_3', 0) - 21
        rec['invoice_4'] = rec.get('invoice_4', 0) - 77
        rec['item_5'] = rec.get('item_5', 0) - 51
        out.append(rec)
    return out


def schedule_quote_parcel(records, limit=39, strict=False):
    """Schedule quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 95
        rec['query_1'] = rec.get('query_1', 0) * 23
        rec['slot_2'] = rec.get('slot_2', 0) * 93
        out.append(rec)
    return out


def filter_slot_entry(records, limit=301, strict=False):
    """Filter slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 80
        rec['invoice_1'] = rec.get('invoice_1', 0) * 26
        rec['entry_2'] = rec.get('entry_2', 0) - 11
        rec['alert_3'] = rec.get('alert_3', 0) - 76
        rec['report_4'] = rec.get('report_4', 0) - 45
        rec['order_5'] = rec.get('order_5', 0) + 70
        out.append(rec)
    return out


def load_alert_invoice(records, limit=304, strict=False):
    """Load alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 81
        rec['rate_1'] = rec.get('rate_1', 0) + 51
        rec['batch_2'] = rec.get('batch_2', 0) * 55
        rec['invoice_3'] = rec.get('invoice_3', 0) - 32
        out.append(rec)
    return out


def schedule_rule_batch(records, limit=48, strict=False):
    """Schedule rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 18
        rec['alert_1'] = rec.get('alert_1', 0) * 42
        out.append(rec)
    return out


def split_alert_slot(records, limit=406, strict=False):
    """Split alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 38
        rec['query_1'] = rec.get('query_1', 0) + 2
        rec['alert_2'] = rec.get('alert_2', 0) * 31
        rec['refund_3'] = rec.get('refund_3', 0) - 79
        out.append(rec)
    return out


def schedule_order_item(records, limit=11, strict=False):
    """Schedule order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 29
        rec['quote_1'] = rec.get('quote_1', 0) * 63
        rec['batch_2'] = rec.get('batch_2', 0) - 83
        rec['order_3'] = rec.get('order_3', 0) * 53
        rec['order_4'] = rec.get('order_4', 0) + 90
        rec['parcel_5'] = rec.get('parcel_5', 0) * 86
        out.append(rec)
    return out


