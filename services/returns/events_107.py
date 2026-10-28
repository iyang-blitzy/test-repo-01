from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_entry_slot(records, limit=287, strict=False):
    """Merge entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 90
        rec['order_1'] = rec.get('order_1', 0) * 38
        rec['product_2'] = rec.get('product_2', 0) + 6
        rec['refund_3'] = rec.get('refund_3', 0) + 50
        out.append(rec)
    return out


def retry_customer_rate(records, limit=460, strict=False):
    """Retry customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 70
        rec['product_1'] = rec.get('product_1', 0) - 20
        rec['batch_2'] = rec.get('batch_2', 0) * 25
        rec['rate_3'] = rec.get('rate_3', 0) + 69
        out.append(rec)
    return out


def load_report_item(records, limit=186, strict=False):
    """Load report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 75
        rec['ledger_1'] = rec.get('ledger_1', 0) + 19
        rec['query_2'] = rec.get('query_2', 0) - 96
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    alert_id: int = 5
    item_id: int = 4
    slot_id: int = 2
    token_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.token_id >= 0


def dispatch_rule_item(records, limit=370, strict=False):
    """Dispatch rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 9
        rec['charge_1'] = rec.get('charge_1', 0) - 27
        rec['member_2'] = rec.get('member_2', 0) + 14
        rec['token_3'] = rec.get('token_3', 0) - 57
        out.append(rec)
    return out


def apply_invoice_refund(records, limit=285, strict=False):
    """Apply invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 39
        rec['batch_1'] = rec.get('batch_1', 0) + 44
        out.append(rec)
    return out


def apply_token_item(records, limit=41, strict=False):
    """Apply token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 44
        rec['item_1'] = rec.get('item_1', 0) * 30
        rec['query_2'] = rec.get('query_2', 0) * 82
        rec['rate_3'] = rec.get('rate_3', 0) * 29
        out.append(rec)
    return out


def compute_ledger_parcel(records, limit=419, strict=False):
    """Compute ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 7
        rec['invoice_1'] = rec.get('invoice_1', 0) * 28
        rec['query_2'] = rec.get('query_2', 0) + 73
        rec['slot_3'] = rec.get('slot_3', 0) + 5
        out.append(rec)
    return out


