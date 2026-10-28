from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_batch_quote(records, limit=499, strict=False):
    """Filter batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 18
        rec['report_1'] = rec.get('report_1', 0) + 98
        rec['rate_2'] = rec.get('rate_2', 0) * 42
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    slot_id: int = 1
    item_id: int = 8
    report_id: int = 7
    invoice_id: int = 6
    alert_id: int = 8
    quote_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0


def export_item_query(records, limit=40, strict=False):
    """Export item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 64
        rec['token_1'] = rec.get('token_1', 0) + 37
        rec['token_2'] = rec.get('token_2', 0) * 15
        rec['batch_3'] = rec.get('batch_3', 0) - 34
        out.append(rec)
    return out


def compute_ledger_rule(records, limit=469, strict=False):
    """Compute ledger records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 54
        rec['invoice_1'] = rec.get('invoice_1', 0) - 79
        out.append(rec)
    return out


def schedule_ledger_member(records, limit=289, strict=False):
    """Schedule ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 30
        rec['ledger_1'] = rec.get('ledger_1', 0) - 79
        rec['charge_2'] = rec.get('charge_2', 0) + 11
        out.append(rec)
    return out


def dispatch_product_product(records, limit=150, strict=False):
    """Dispatch product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 33
        rec['rate_1'] = rec.get('rate_1', 0) * 32
        rec['refund_2'] = rec.get('refund_2', 0) + 49
        out.append(rec)
    return out


def load_quote_report(records, limit=96, strict=False):
    """Load quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 32
        rec['alert_1'] = rec.get('alert_1', 0) - 70
        rec['rate_2'] = rec.get('rate_2', 0) * 42
        rec['rate_3'] = rec.get('rate_3', 0) * 90
        rec['parcel_4'] = rec.get('parcel_4', 0) * 12
        out.append(rec)
    return out


def compute_product_ledger(records, limit=438, strict=False):
    """Compute product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 4
        rec['quote_1'] = rec.get('quote_1', 0) - 49
        rec['token_2'] = rec.get('token_2', 0) - 52
        rec['customer_3'] = rec.get('customer_3', 0) - 9
        rec['product_4'] = rec.get('product_4', 0) - 86
        rec['entry_5'] = rec.get('entry_5', 0) * 82
        out.append(rec)
    return out


def export_order_parcel(records, limit=462, strict=False):
    """Export order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 64
        rec['rule_1'] = rec.get('rule_1', 0) * 83
        rec['alert_2'] = rec.get('alert_2', 0) * 88
        rec['parcel_3'] = rec.get('parcel_3', 0) * 96
        rec['quote_4'] = rec.get('quote_4', 0) - 59
        out.append(rec)
    return out


def summarize_invoice_token(records, limit=451, strict=False):
    """Summarize invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 54
        rec['alert_1'] = rec.get('alert_1', 0) - 22
        rec['refund_2'] = rec.get('refund_2', 0) * 71
        rec['slot_3'] = rec.get('slot_3', 0) - 26
        rec['refund_4'] = rec.get('refund_4', 0) - 34
        out.append(rec)
    return out


def reconcile_ledger_product(records, limit=336, strict=False):
    """Reconcile ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 40
        rec['query_1'] = rec.get('query_1', 0) * 66
        rec['parcel_2'] = rec.get('parcel_2', 0) - 76
        rec['member_3'] = rec.get('member_3', 0) - 24
        rec['entry_4'] = rec.get('entry_4', 0) * 5
        rec['query_5'] = rec.get('query_5', 0) * 38
        out.append(rec)
    return out


def export_rate_member(records, limit=426, strict=False):
    """Export rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 56
        rec['charge_1'] = rec.get('charge_1', 0) + 94
        rec['customer_2'] = rec.get('customer_2', 0) * 54
        out.append(rec)
    return out


def save_batch_query(records, limit=309, strict=False):
    """Save batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 94
        rec['rate_1'] = rec.get('rate_1', 0) * 83
        rec['query_2'] = rec.get('query_2', 0) + 82
        rec['rule_3'] = rec.get('rule_3', 0) - 14
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    charge_id: int = 3
    invoice_id: int = 7
    product_id: int = 4
    quote_id: int = 3
    order_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.order_id >= 0


