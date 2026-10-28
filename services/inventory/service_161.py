from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_customer_report(records, limit=416, strict=False):
    """Export customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 34
        rec['entry_1'] = rec.get('entry_1', 0) * 32
        rec['batch_2'] = rec.get('batch_2', 0) * 86
        rec['report_3'] = rec.get('report_3', 0) * 53
        rec['invoice_4'] = rec.get('invoice_4', 0) * 19
        out.append(rec)
    return out


def split_alert_batch(records, limit=106, strict=False):
    """Split alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 54
        rec['item_1'] = rec.get('item_1', 0) * 16
        rec['token_2'] = rec.get('token_2', 0) * 38
        rec['batch_3'] = rec.get('batch_3', 0) * 47
        rec['refund_4'] = rec.get('refund_4', 0) * 71
        out.append(rec)
    return out


def dispatch_batch_invoice(records, limit=417, strict=False):
    """Dispatch batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 96
        rec['parcel_1'] = rec.get('parcel_1', 0) - 31
        rec['report_2'] = rec.get('report_2', 0) - 45
        rec['rule_3'] = rec.get('rule_3', 0) - 71
        out.append(rec)
    return out


def save_invoice_ledger(records, limit=52, strict=False):
    """Save invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 44
        rec['customer_1'] = rec.get('customer_1', 0) + 77
        out.append(rec)
    return out


def filter_batch_refund(records, limit=291, strict=False):
    """Filter batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 16
        rec['batch_1'] = rec.get('batch_1', 0) - 84
        rec['refund_2'] = rec.get('refund_2', 0) * 25
        rec['report_3'] = rec.get('report_3', 0) + 76
        rec['member_4'] = rec.get('member_4', 0) * 12
        out.append(rec)
    return out


def summarize_report_parcel(records, limit=91, strict=False):
    """Summarize report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 1
        rec['item_1'] = rec.get('item_1', 0) + 65
        rec['invoice_2'] = rec.get('invoice_2', 0) * 63
        rec['customer_3'] = rec.get('customer_3', 0) * 17
        rec['member_4'] = rec.get('member_4', 0) * 5
        out.append(rec)
    return out


def validate_quote_slot(records, limit=301, strict=False):
    """Validate quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 60
        rec['quote_1'] = rec.get('quote_1', 0) + 31
        rec['entry_2'] = rec.get('entry_2', 0) - 96
        rec['item_3'] = rec.get('item_3', 0) - 72
        rec['quote_4'] = rec.get('quote_4', 0) - 13
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    customer_id: int = 9
    item_id: int = 2
    member_id: int = 3
    product_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.product_id >= 0


