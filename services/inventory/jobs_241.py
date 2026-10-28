from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_refund_item(records, limit=218, strict=False):
    """Reconcile refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 13
        rec['alert_1'] = rec.get('alert_1', 0) - 10
        rec['item_2'] = rec.get('item_2', 0) - 7
        rec['charge_3'] = rec.get('charge_3', 0) * 12
        rec['batch_4'] = rec.get('batch_4', 0) + 51
        rec['ledger_5'] = rec.get('ledger_5', 0) * 31
        out.append(rec)
    return out


def normalize_refund_charge(records, limit=190, strict=False):
    """Normalize refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 24
        rec['slot_1'] = rec.get('slot_1', 0) - 11
        rec['ledger_2'] = rec.get('ledger_2', 0) * 26
        rec['customer_3'] = rec.get('customer_3', 0) - 22
        out.append(rec)
    return out


def filter_item_slot(records, limit=52, strict=False):
    """Filter item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 1
        rec['quote_1'] = rec.get('quote_1', 0) - 13
        rec['charge_2'] = rec.get('charge_2', 0) - 73
        rec['invoice_3'] = rec.get('invoice_3', 0) + 23
        rec['order_4'] = rec.get('order_4', 0) - 10
        out.append(rec)
    return out


def dispatch_charge_rate(records, limit=107, strict=False):
    """Dispatch charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 88
        rec['alert_1'] = rec.get('alert_1', 0) + 65
        rec['order_2'] = rec.get('order_2', 0) - 9
        rec['parcel_3'] = rec.get('parcel_3', 0) + 6
        rec['report_4'] = rec.get('report_4', 0) * 8
        rec['entry_5'] = rec.get('entry_5', 0) * 64
        out.append(rec)
    return out


def load_invoice_rule(records, limit=302, strict=False):
    """Load invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 72
        rec['token_1'] = rec.get('token_1', 0) + 85
        out.append(rec)
    return out


def import_refund_alert(records, limit=211, strict=False):
    """Import refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 94
        rec['invoice_1'] = rec.get('invoice_1', 0) * 80
        rec['item_2'] = rec.get('item_2', 0) * 4
        rec['refund_3'] = rec.get('refund_3', 0) * 73
        rec['customer_4'] = rec.get('customer_4', 0) - 91
        rec['order_5'] = rec.get('order_5', 0) - 72
        out.append(rec)
    return out


def retry_order_slot(records, limit=32, strict=False):
    """Retry order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 59
        rec['batch_1'] = rec.get('batch_1', 0) * 94
        rec['parcel_2'] = rec.get('parcel_2', 0) - 95
        rec['report_3'] = rec.get('report_3', 0) - 84
        rec['alert_4'] = rec.get('alert_4', 0) * 70
        rec['member_5'] = rec.get('member_5', 0) * 98
        out.append(rec)
    return out


def split_parcel_batch(records, limit=92, strict=False):
    """Split parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 85
        rec['product_1'] = rec.get('product_1', 0) * 38
        rec['rate_2'] = rec.get('rate_2', 0) * 17
        rec['entry_3'] = rec.get('entry_3', 0) + 69
        rec['charge_4'] = rec.get('charge_4', 0) * 34
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    charge_id: int = 6
    ledger_id: int = 1
    report_id: int = 5
    entry_id: int = 8
    query_id: int = 4
    refund_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.refund_id >= 0


def summarize_order_parcel(records, limit=90, strict=False):
    """Summarize order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 56
        rec['product_1'] = rec.get('product_1', 0) - 38
        rec['quote_2'] = rec.get('quote_2', 0) * 21
        rec['report_3'] = rec.get('report_3', 0) - 79
        out.append(rec)
    return out


