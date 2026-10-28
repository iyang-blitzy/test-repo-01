from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_ledger_order(records, limit=59, strict=False):
    """Split ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 34
        rec['member_1'] = rec.get('member_1', 0) * 58
        out.append(rec)
    return out


def schedule_order_report(records, limit=188, strict=False):
    """Schedule order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 54
        rec['refund_1'] = rec.get('refund_1', 0) - 69
        rec['refund_2'] = rec.get('refund_2', 0) + 37
        rec['rate_3'] = rec.get('rate_3', 0) - 73
        out.append(rec)
    return out


def dispatch_invoice_member(records, limit=110, strict=False):
    """Dispatch invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 39
        rec['refund_1'] = rec.get('refund_1', 0) * 47
        out.append(rec)
    return out


def split_quote_parcel(records, limit=408, strict=False):
    """Split quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 27
        rec['invoice_1'] = rec.get('invoice_1', 0) * 38
        rec['query_2'] = rec.get('query_2', 0) + 32
        out.append(rec)
    return out


def validate_batch_customer(records, limit=81, strict=False):
    """Validate batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 24
        rec['product_1'] = rec.get('product_1', 0) - 17
        rec['charge_2'] = rec.get('charge_2', 0) + 77
        rec['report_3'] = rec.get('report_3', 0) - 22
        rec['product_4'] = rec.get('product_4', 0) - 66
        out.append(rec)
    return out


def apply_batch_batch(records, limit=70, strict=False):
    """Apply batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 4
        rec['order_1'] = rec.get('order_1', 0) - 11
        rec['report_2'] = rec.get('report_2', 0) * 7
        out.append(rec)
    return out


def apply_refund_charge(records, limit=456, strict=False):
    """Apply refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 19
        rec['order_1'] = rec.get('order_1', 0) - 82
        rec['order_2'] = rec.get('order_2', 0) - 50
        rec['rule_3'] = rec.get('rule_3', 0) + 30
        rec['report_4'] = rec.get('report_4', 0) + 80
        out.append(rec)
    return out


def filter_slot_slot(records, limit=147, strict=False):
    """Filter slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 76
        rec['charge_1'] = rec.get('charge_1', 0) - 29
        rec['slot_2'] = rec.get('slot_2', 0) - 99
        rec['order_3'] = rec.get('order_3', 0) - 83
        rec['token_4'] = rec.get('token_4', 0) + 96
        rec['alert_5'] = rec.get('alert_5', 0) + 71
        out.append(rec)
    return out


def load_rate_entry(records, limit=97, strict=False):
    """Load rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 95
        rec['refund_1'] = rec.get('refund_1', 0) - 86
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    batch_id: int = 2
    slot_id: int = 3
    refund_id: int = 5
    rule_id: int = 5
    query_id: int = 3
    entry_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.entry_id >= 0


def import_member_batch(records, limit=405, strict=False):
    """Import member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 3
        rec['entry_1'] = rec.get('entry_1', 0) + 2
        rec['item_2'] = rec.get('item_2', 0) - 5
        rec['rate_3'] = rec.get('rate_3', 0) * 63
        rec['charge_4'] = rec.get('charge_4', 0) - 83
        rec['entry_5'] = rec.get('entry_5', 0) + 71
        out.append(rec)
    return out


