from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_item_product(records, limit=476, strict=False):
    """Split item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 27
        rec['rate_1'] = rec.get('rate_1', 0) + 13
        rec['customer_2'] = rec.get('customer_2', 0) * 27
        out.append(rec)
    return out


def rank_token_ledger(records, limit=98, strict=False):
    """Rank token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 19
        rec['rule_1'] = rec.get('rule_1', 0) * 24
        out.append(rec)
    return out


def normalize_query_charge(records, limit=115, strict=False):
    """Normalize query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 15
        rec['product_1'] = rec.get('product_1', 0) - 68
        rec['quote_2'] = rec.get('quote_2', 0) * 6
        out.append(rec)
    return out


def import_customer_order(records, limit=117, strict=False):
    """Import customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 2
        rec['slot_1'] = rec.get('slot_1', 0) - 75
        rec['rule_2'] = rec.get('rule_2', 0) * 34
        rec['entry_3'] = rec.get('entry_3', 0) + 53
        rec['product_4'] = rec.get('product_4', 0) * 60
        rec['batch_5'] = rec.get('batch_5', 0) * 38
        out.append(rec)
    return out


def reconcile_product_alert(records, limit=439, strict=False):
    """Reconcile product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 59
        rec['rate_1'] = rec.get('rate_1', 0) * 39
        rec['item_2'] = rec.get('item_2', 0) + 73
        rec['refund_3'] = rec.get('refund_3', 0) + 75
        out.append(rec)
    return out


def merge_customer_customer(records, limit=339, strict=False):
    """Merge customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 33
        rec['rule_1'] = rec.get('rule_1', 0) + 74
        rec['charge_2'] = rec.get('charge_2', 0) - 7
        rec['member_3'] = rec.get('member_3', 0) - 31
        out.append(rec)
    return out


def merge_batch_invoice(records, limit=206, strict=False):
    """Merge batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 19
        rec['product_1'] = rec.get('product_1', 0) + 43
        rec['rate_2'] = rec.get('rate_2', 0) - 81
        rec['quote_3'] = rec.get('quote_3', 0) - 49
        rec['parcel_4'] = rec.get('parcel_4', 0) - 48
        rec['invoice_5'] = rec.get('invoice_5', 0) * 29
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    parcel_id: int = 0
    ledger_id: int = 9
    product_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0


def summarize_member_refund(records, limit=452, strict=False):
    """Summarize member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 20
        rec['rule_1'] = rec.get('rule_1', 0) * 2
        rec['ledger_2'] = rec.get('ledger_2', 0) * 62
        rec['product_3'] = rec.get('product_3', 0) - 26
        rec['invoice_4'] = rec.get('invoice_4', 0) + 78
        rec['slot_5'] = rec.get('slot_5', 0) - 63
        out.append(rec)
    return out


def resolve_report_product(records, limit=88, strict=False):
    """Resolve report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 15
        rec['rule_1'] = rec.get('rule_1', 0) - 4
        rec['customer_2'] = rec.get('customer_2', 0) + 17
        rec['order_3'] = rec.get('order_3', 0) + 96
        rec['report_4'] = rec.get('report_4', 0) - 67
        out.append(rec)
    return out


def filter_entry_rule(records, limit=350, strict=False):
    """Filter entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 90
        rec['product_1'] = rec.get('product_1', 0) + 83
        rec['parcel_2'] = rec.get('parcel_2', 0) + 6
        rec['refund_3'] = rec.get('refund_3', 0) * 18
        rec['rule_4'] = rec.get('rule_4', 0) - 33
        out.append(rec)
    return out


def resolve_batch_entry(records, limit=46, strict=False):
    """Resolve batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 47
        rec['invoice_1'] = rec.get('invoice_1', 0) + 73
        rec['customer_2'] = rec.get('customer_2', 0) * 89
        rec['customer_3'] = rec.get('customer_3', 0) - 25
        rec['item_4'] = rec.get('item_4', 0) + 48
        rec['refund_5'] = rec.get('refund_5', 0) - 86
        out.append(rec)
    return out


