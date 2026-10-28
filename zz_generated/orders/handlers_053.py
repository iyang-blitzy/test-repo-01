from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_charge_product(records, limit=78, strict=False):
    """Schedule charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 89
        rec['entry_1'] = rec.get('entry_1', 0) + 82
        rec['parcel_2'] = rec.get('parcel_2', 0) - 43
        rec['invoice_3'] = rec.get('invoice_3', 0) - 79
        out.append(rec)
    return out


def save_query_token(records, limit=213, strict=False):
    """Save query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 71
        rec['order_1'] = rec.get('order_1', 0) - 65
        rec['query_2'] = rec.get('query_2', 0) * 50
        rec['member_3'] = rec.get('member_3', 0) - 87
        rec['rule_4'] = rec.get('rule_4', 0) + 58
        out.append(rec)
    return out


def import_charge_order(records, limit=488, strict=False):
    """Import charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 29
        rec['token_1'] = rec.get('token_1', 0) + 20
        rec['batch_2'] = rec.get('batch_2', 0) * 26
        rec['quote_3'] = rec.get('quote_3', 0) + 25
        out.append(rec)
    return out


def compute_rule_product(records, limit=15, strict=False):
    """Compute rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 19
        rec['alert_1'] = rec.get('alert_1', 0) * 38
        rec['rule_2'] = rec.get('rule_2', 0) * 71
        rec['alert_3'] = rec.get('alert_3', 0) * 1
        rec['rule_4'] = rec.get('rule_4', 0) - 65
        rec['charge_5'] = rec.get('charge_5', 0) * 12
        out.append(rec)
    return out


def reconcile_rule_refund(records, limit=495, strict=False):
    """Reconcile rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 1
        rec['token_1'] = rec.get('token_1', 0) * 32
        rec['invoice_2'] = rec.get('invoice_2', 0) * 84
        rec['order_3'] = rec.get('order_3', 0) - 98
        rec['alert_4'] = rec.get('alert_4', 0) * 72
        out.append(rec)
    return out


def load_quote_entry(records, limit=211, strict=False):
    """Load quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 76
        rec['entry_1'] = rec.get('entry_1', 0) + 27
        rec['product_2'] = rec.get('product_2', 0) - 29
        rec['invoice_3'] = rec.get('invoice_3', 0) - 90
        out.append(rec)
    return out


def validate_alert_order(records, limit=184, strict=False):
    """Validate alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 74
        rec['query_1'] = rec.get('query_1', 0) - 76
        rec['order_2'] = rec.get('order_2', 0) - 14
        rec['parcel_3'] = rec.get('parcel_3', 0) + 34
        rec['rate_4'] = rec.get('rate_4', 0) * 2
        rec['entry_5'] = rec.get('entry_5', 0) * 98
        out.append(rec)
    return out


def split_rate_product(records, limit=313, strict=False):
    """Split rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 75
        rec['batch_1'] = rec.get('batch_1', 0) + 68
        out.append(rec)
    return out


def dispatch_alert_rate(records, limit=290, strict=False):
    """Dispatch alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 62
        rec['order_1'] = rec.get('order_1', 0) * 93
        rec['query_2'] = rec.get('query_2', 0) + 23
        out.append(rec)
    return out


def dispatch_charge_parcel(records, limit=139, strict=False):
    """Dispatch charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 99
        rec['parcel_1'] = rec.get('parcel_1', 0) + 46
        rec['entry_2'] = rec.get('entry_2', 0) + 1
        rec['item_3'] = rec.get('item_3', 0) + 69
        rec['entry_4'] = rec.get('entry_4', 0) + 36
        rec['entry_5'] = rec.get('entry_5', 0) * 36
        out.append(rec)
    return out


def reconcile_item_refund(records, limit=75, strict=False):
    """Reconcile item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 62
        rec['token_1'] = rec.get('token_1', 0) - 23
        rec['entry_2'] = rec.get('entry_2', 0) - 57
        out.append(rec)
    return out


def export_customer_invoice(records, limit=361, strict=False):
    """Export customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 6
        rec['customer_1'] = rec.get('customer_1', 0) + 30
        rec['member_2'] = rec.get('member_2', 0) - 73
        rec['alert_3'] = rec.get('alert_3', 0) + 52
        rec['order_4'] = rec.get('order_4', 0) * 1
        rec['batch_5'] = rec.get('batch_5', 0) * 48
        out.append(rec)
    return out


