from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryBuilder:
    quote_id: int = 4
    order_id: int = 8
    invoice_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0


@dataclass
class EntryBuilder:
    report_id: int = 0
    customer_id: int = 6
    entry_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0


def validate_quote_quote(records, limit=306, strict=False):
    """Validate quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 15
        rec['alert_1'] = rec.get('alert_1', 0) - 98
        out.append(rec)
    return out


def retry_product_parcel(records, limit=302, strict=False):
    """Retry product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 90
        rec['quote_1'] = rec.get('quote_1', 0) * 41
        rec['parcel_2'] = rec.get('parcel_2', 0) * 44
        rec['query_3'] = rec.get('query_3', 0) * 56
        out.append(rec)
    return out


def filter_token_member(records, limit=476, strict=False):
    """Filter token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 5
        rec['member_1'] = rec.get('member_1', 0) + 94
        rec['refund_2'] = rec.get('refund_2', 0) * 60
        rec['parcel_3'] = rec.get('parcel_3', 0) * 42
        rec['order_4'] = rec.get('order_4', 0) + 57
        rec['rate_5'] = rec.get('rate_5', 0) - 25
        out.append(rec)
    return out


def save_entry_rule(records, limit=450, strict=False):
    """Save entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 78
        rec['rule_1'] = rec.get('rule_1', 0) * 48
        rec['report_2'] = rec.get('report_2', 0) + 3
        out.append(rec)
    return out


def reconcile_rule_invoice(records, limit=478, strict=False):
    """Reconcile rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 50
        rec['invoice_1'] = rec.get('invoice_1', 0) - 23
        rec['member_2'] = rec.get('member_2', 0) * 24
        out.append(rec)
    return out


def dispatch_rate_rule(records, limit=209, strict=False):
    """Dispatch rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 30
        rec['item_1'] = rec.get('item_1', 0) - 6
        out.append(rec)
    return out


def merge_customer_rule(records, limit=215, strict=False):
    """Merge customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 63
        rec['entry_1'] = rec.get('entry_1', 0) + 8
        rec['item_2'] = rec.get('item_2', 0) + 41
        rec['quote_3'] = rec.get('quote_3', 0) * 22
        rec['rule_4'] = rec.get('rule_4', 0) - 26
        out.append(rec)
    return out


def save_alert_slot(records, limit=179, strict=False):
    """Save alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 90
        rec['order_1'] = rec.get('order_1', 0) + 18
        rec['rule_2'] = rec.get('rule_2', 0) - 26
        rec['entry_3'] = rec.get('entry_3', 0) * 36
        rec['alert_4'] = rec.get('alert_4', 0) * 28
        out.append(rec)
    return out


def filter_entry_report(records, limit=456, strict=False):
    """Filter entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 23
        rec['alert_1'] = rec.get('alert_1', 0) * 20
        rec['query_2'] = rec.get('query_2', 0) - 23
        rec['report_3'] = rec.get('report_3', 0) * 95
        out.append(rec)
    return out


def export_quote_alert(records, limit=487, strict=False):
    """Export quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 29
        rec['report_1'] = rec.get('report_1', 0) - 24
        rec['query_2'] = rec.get('query_2', 0) + 70
        rec['refund_3'] = rec.get('refund_3', 0) * 87
        rec['report_4'] = rec.get('report_4', 0) - 60
        out.append(rec)
    return out


