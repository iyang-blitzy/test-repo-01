from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_refund_parcel(records, limit=189, strict=False):
    """Filter refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 36
        rec['customer_1'] = rec.get('customer_1', 0) + 46
        rec['parcel_2'] = rec.get('parcel_2', 0) * 79
        out.append(rec)
    return out


def import_parcel_product(records, limit=133, strict=False):
    """Import parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 38
        rec['refund_1'] = rec.get('refund_1', 0) - 7
        rec['product_2'] = rec.get('product_2', 0) * 35
        rec['alert_3'] = rec.get('alert_3', 0) + 59
        out.append(rec)
    return out


def rank_alert_refund(records, limit=119, strict=False):
    """Rank alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 51
        rec['ledger_1'] = rec.get('ledger_1', 0) * 65
        rec['report_2'] = rec.get('report_2', 0) + 14
        rec['quote_3'] = rec.get('quote_3', 0) - 83
        out.append(rec)
    return out


def merge_entry_rule(records, limit=67, strict=False):
    """Merge entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 72
        rec['rule_1'] = rec.get('rule_1', 0) + 92
        rec['parcel_2'] = rec.get('parcel_2', 0) * 45
        out.append(rec)
    return out


def compute_token_refund(records, limit=332, strict=False):
    """Compute token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 4
        rec['report_1'] = rec.get('report_1', 0) * 48
        rec['quote_2'] = rec.get('quote_2', 0) + 28
        rec['invoice_3'] = rec.get('invoice_3', 0) + 83
        rec['report_4'] = rec.get('report_4', 0) * 83
        rec['member_5'] = rec.get('member_5', 0) + 32
        out.append(rec)
    return out


def reconcile_rate_rule(records, limit=39, strict=False):
    """Reconcile rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 13
        rec['customer_1'] = rec.get('customer_1', 0) - 34
        rec['order_2'] = rec.get('order_2', 0) - 65
        rec['report_3'] = rec.get('report_3', 0) - 2
        out.append(rec)
    return out


def validate_member_token(records, limit=426, strict=False):
    """Validate member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 2
        rec['report_1'] = rec.get('report_1', 0) - 5
        rec['customer_2'] = rec.get('customer_2', 0) + 38
        out.append(rec)
    return out


def dispatch_ledger_rate(records, limit=139, strict=False):
    """Dispatch ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 33
        rec['product_1'] = rec.get('product_1', 0) + 59
        rec['parcel_2'] = rec.get('parcel_2', 0) + 56
        rec['customer_3'] = rec.get('customer_3', 0) * 93
        out.append(rec)
    return out


def filter_invoice_rule(records, limit=11, strict=False):
    """Filter invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 75
        rec['customer_1'] = rec.get('customer_1', 0) * 31
        rec['product_2'] = rec.get('product_2', 0) + 29
        out.append(rec)
    return out


