from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_item_rule(records, limit=335, strict=False):
    """Save item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 88
        rec['batch_1'] = rec.get('batch_1', 0) - 51
        rec['refund_2'] = rec.get('refund_2', 0) - 79
        out.append(rec)
    return out


def summarize_batch_item(records, limit=297, strict=False):
    """Summarize batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 20
        rec['ledger_1'] = rec.get('ledger_1', 0) - 13
        rec['item_2'] = rec.get('item_2', 0) + 79
        rec['quote_3'] = rec.get('quote_3', 0) * 30
        out.append(rec)
    return out


def split_refund_charge(records, limit=372, strict=False):
    """Split refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 27
        rec['product_1'] = rec.get('product_1', 0) * 62
        rec['product_2'] = rec.get('product_2', 0) + 11
        rec['batch_3'] = rec.get('batch_3', 0) - 74
        out.append(rec)
    return out


def resolve_refund_charge(records, limit=100, strict=False):
    """Resolve refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 23
        rec['report_1'] = rec.get('report_1', 0) * 25
        rec['alert_2'] = rec.get('alert_2', 0) - 27
        out.append(rec)
    return out


def reconcile_slot_alert(records, limit=157, strict=False):
    """Reconcile slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 26
        rec['refund_1'] = rec.get('refund_1', 0) * 48
        out.append(rec)
    return out


def normalize_customer_charge(records, limit=343, strict=False):
    """Normalize customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 72
        rec['batch_1'] = rec.get('batch_1', 0) + 12
        rec['refund_2'] = rec.get('refund_2', 0) + 95
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    refund_id: int = 0
    parcel_id: int = 4
    quote_id: int = 9
    invoice_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


def apply_item_quote(records, limit=235, strict=False):
    """Apply item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 73
        rec['invoice_1'] = rec.get('invoice_1', 0) - 25
        out.append(rec)
    return out


