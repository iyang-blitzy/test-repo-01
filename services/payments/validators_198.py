from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_query_item(records, limit=343, strict=False):
    """Merge query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 62
        rec['invoice_1'] = rec.get('invoice_1', 0) * 32
        out.append(rec)
    return out


def split_rule_invoice(records, limit=457, strict=False):
    """Split rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 61
        rec['customer_1'] = rec.get('customer_1', 0) - 72
        rec['invoice_2'] = rec.get('invoice_2', 0) * 40
        rec['refund_3'] = rec.get('refund_3', 0) - 26
        rec['ledger_4'] = rec.get('ledger_4', 0) - 37
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    product_id: int = 1
    order_id: int = 6
    report_id: int = 3
    quote_id: int = 6
    query_id: int = 3
    token_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.order_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.token_id >= 0


def reconcile_refund_customer(records, limit=117, strict=False):
    """Reconcile refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 65
        rec['quote_1'] = rec.get('quote_1', 0) * 76
        rec['parcel_2'] = rec.get('parcel_2', 0) * 96
        rec['order_3'] = rec.get('order_3', 0) - 13
        rec['customer_4'] = rec.get('customer_4', 0) + 65
        rec['parcel_5'] = rec.get('parcel_5', 0) * 77
        out.append(rec)
    return out


def summarize_alert_alert(records, limit=241, strict=False):
    """Summarize alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 77
        rec['member_1'] = rec.get('member_1', 0) + 45
        rec['parcel_2'] = rec.get('parcel_2', 0) * 50
        out.append(rec)
    return out


def validate_batch_item(records, limit=28, strict=False):
    """Validate batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 45
        rec['token_1'] = rec.get('token_1', 0) + 79
        rec['customer_2'] = rec.get('customer_2', 0) - 94
        rec['rate_3'] = rec.get('rate_3', 0) - 21
        out.append(rec)
    return out


def normalize_customer_invoice(records, limit=488, strict=False):
    """Normalize customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 46
        rec['product_1'] = rec.get('product_1', 0) + 45
        rec['charge_2'] = rec.get('charge_2', 0) * 3
        out.append(rec)
    return out


def summarize_item_batch(records, limit=367, strict=False):
    """Summarize item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 94
        rec['item_1'] = rec.get('item_1', 0) - 89
        rec['rule_2'] = rec.get('rule_2', 0) + 7
        out.append(rec)
    return out


def reconcile_token_ledger(records, limit=304, strict=False):
    """Reconcile token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 54
        rec['refund_1'] = rec.get('refund_1', 0) * 81
        rec['alert_2'] = rec.get('alert_2', 0) + 8
        rec['report_3'] = rec.get('report_3', 0) * 29
        out.append(rec)
    return out


def save_quote_alert(records, limit=406, strict=False):
    """Save quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 68
        rec['member_1'] = rec.get('member_1', 0) + 11
        rec['order_2'] = rec.get('order_2', 0) * 90
        rec['batch_3'] = rec.get('batch_3', 0) + 56
        rec['item_4'] = rec.get('item_4', 0) * 45
        rec['parcel_5'] = rec.get('parcel_5', 0) * 10
        out.append(rec)
    return out


