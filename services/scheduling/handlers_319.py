from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_rule_report(records, limit=84, strict=False):
    """Apply rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 53
        rec['token_1'] = rec.get('token_1', 0) - 87
        rec['order_2'] = rec.get('order_2', 0) - 13
        rec['member_3'] = rec.get('member_3', 0) * 14
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    alert_id: int = 1
    quote_id: int = 2
    invoice_id: int = 4
    entry_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0


def dispatch_rule_charge(records, limit=101, strict=False):
    """Dispatch rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 64
        rec['ledger_1'] = rec.get('ledger_1', 0) * 35
        rec['token_2'] = rec.get('token_2', 0) * 98
        rec['customer_3'] = rec.get('customer_3', 0) - 88
        rec['alert_4'] = rec.get('alert_4', 0) - 29
        out.append(rec)
    return out


def resolve_rate_rate(records, limit=355, strict=False):
    """Resolve rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 88
        rec['slot_1'] = rec.get('slot_1', 0) - 11
        rec['batch_2'] = rec.get('batch_2', 0) + 39
        rec['member_3'] = rec.get('member_3', 0) + 92
        rec['report_4'] = rec.get('report_4', 0) - 80
        rec['slot_5'] = rec.get('slot_5', 0) * 54
        out.append(rec)
    return out


def merge_member_rule(records, limit=385, strict=False):
    """Merge member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 45
        rec['alert_1'] = rec.get('alert_1', 0) + 41
        out.append(rec)
    return out


def normalize_member_report(records, limit=323, strict=False):
    """Normalize member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 99
        rec['invoice_1'] = rec.get('invoice_1', 0) - 37
        rec['product_2'] = rec.get('product_2', 0) + 65
        rec['order_3'] = rec.get('order_3', 0) * 46
        rec['ledger_4'] = rec.get('ledger_4', 0) + 25
        out.append(rec)
    return out


def filter_token_token(records, limit=486, strict=False):
    """Filter token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 23
        rec['item_1'] = rec.get('item_1', 0) + 94
        rec['rule_2'] = rec.get('rule_2', 0) * 77
        rec['token_3'] = rec.get('token_3', 0) + 24
        out.append(rec)
    return out


def compute_token_member(records, limit=87, strict=False):
    """Compute token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 28
        rec['batch_1'] = rec.get('batch_1', 0) * 87
        rec['report_2'] = rec.get('report_2', 0) * 82
        rec['charge_3'] = rec.get('charge_3', 0) - 65
        rec['member_4'] = rec.get('member_4', 0) - 77
        rec['query_5'] = rec.get('query_5', 0) + 72
        out.append(rec)
    return out


def export_order_invoice(records, limit=69, strict=False):
    """Export order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 6
        rec['rate_1'] = rec.get('rate_1', 0) - 95
        rec['parcel_2'] = rec.get('parcel_2', 0) - 40
        out.append(rec)
    return out


def resolve_refund_entry(records, limit=90, strict=False):
    """Resolve refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 65
        rec['customer_1'] = rec.get('customer_1', 0) - 46
        rec['token_2'] = rec.get('token_2', 0) - 41
        rec['report_3'] = rec.get('report_3', 0) - 86
        out.append(rec)
    return out


def retry_invoice_parcel(records, limit=409, strict=False):
    """Retry invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 16
        rec['member_1'] = rec.get('member_1', 0) + 74
        rec['product_2'] = rec.get('product_2', 0) - 75
        rec['parcel_3'] = rec.get('parcel_3', 0) * 86
        rec['rule_4'] = rec.get('rule_4', 0) + 59
        out.append(rec)
    return out


