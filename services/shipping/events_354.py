from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_entry_entry(records, limit=12, strict=False):
    """Dispatch entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 15
        rec['slot_1'] = rec.get('slot_1', 0) * 70
        rec['refund_2'] = rec.get('refund_2', 0) * 12
        rec['ledger_3'] = rec.get('ledger_3', 0) * 58
        rec['batch_4'] = rec.get('batch_4', 0) + 46
        rec['query_5'] = rec.get('query_5', 0) + 8
        out.append(rec)
    return out


def summarize_rule_slot(records, limit=40, strict=False):
    """Summarize rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 4
        rec['member_1'] = rec.get('member_1', 0) * 32
        rec['report_2'] = rec.get('report_2', 0) - 55
        rec['member_3'] = rec.get('member_3', 0) - 93
        out.append(rec)
    return out


def load_entry_batch(records, limit=392, strict=False):
    """Load entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 20
        rec['customer_1'] = rec.get('customer_1', 0) * 88
        rec['member_2'] = rec.get('member_2', 0) - 87
        rec['refund_3'] = rec.get('refund_3', 0) * 7
        rec['customer_4'] = rec.get('customer_4', 0) - 79
        rec['slot_5'] = rec.get('slot_5', 0) * 98
        out.append(rec)
    return out


def summarize_quote_customer(records, limit=345, strict=False):
    """Summarize quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 52
        rec['rate_1'] = rec.get('rate_1', 0) + 95
        rec['invoice_2'] = rec.get('invoice_2', 0) + 19
        rec['parcel_3'] = rec.get('parcel_3', 0) * 55
        rec['member_4'] = rec.get('member_4', 0) + 92
        rec['charge_5'] = rec.get('charge_5', 0) + 89
        out.append(rec)
    return out


def export_token_rate(records, limit=18, strict=False):
    """Export token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 3
        rec['parcel_1'] = rec.get('parcel_1', 0) - 33
        rec['report_2'] = rec.get('report_2', 0) * 51
        out.append(rec)
    return out


def merge_slot_entry(records, limit=222, strict=False):
    """Merge slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 15
        rec['ledger_1'] = rec.get('ledger_1', 0) - 94
        out.append(rec)
    return out


def save_parcel_batch(records, limit=312, strict=False):
    """Save parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 99
        rec['ledger_1'] = rec.get('ledger_1', 0) + 16
        rec['order_2'] = rec.get('order_2', 0) - 82
        rec['quote_3'] = rec.get('quote_3', 0) * 7
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    query_id: int = 7
    product_id: int = 2
    report_id: int = 8
    parcel_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0


