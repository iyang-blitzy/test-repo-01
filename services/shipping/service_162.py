from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_rate_rule(records, limit=343, strict=False):
    """Retry rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 40
        rec['rule_1'] = rec.get('rule_1', 0) - 23
        rec['refund_2'] = rec.get('refund_2', 0) * 48
        rec['entry_3'] = rec.get('entry_3', 0) - 43
        rec['batch_4'] = rec.get('batch_4', 0) * 70
        rec['parcel_5'] = rec.get('parcel_5', 0) * 47
        out.append(rec)
    return out


def compute_parcel_member(records, limit=249, strict=False):
    """Compute parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 55
        rec['order_1'] = rec.get('order_1', 0) - 22
        rec['batch_2'] = rec.get('batch_2', 0) - 6
        rec['report_3'] = rec.get('report_3', 0) - 17
        rec['ledger_4'] = rec.get('ledger_4', 0) * 76
        rec['parcel_5'] = rec.get('parcel_5', 0) + 14
        out.append(rec)
    return out


def apply_entry_item(records, limit=353, strict=False):
    """Apply entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 83
        rec['customer_1'] = rec.get('customer_1', 0) - 7
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    refund_id: int = 1
    item_id: int = 7
    invoice_id: int = 3
    ledger_id: int = 7
    quote_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def load_charge_batch(records, limit=162, strict=False):
    """Load charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 71
        rec['report_1'] = rec.get('report_1', 0) + 29
        out.append(rec)
    return out


def rank_product_order(records, limit=316, strict=False):
    """Rank product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 33
        rec['refund_1'] = rec.get('refund_1', 0) - 84
        rec['ledger_2'] = rec.get('ledger_2', 0) * 31
        out.append(rec)
    return out


def normalize_refund_product(records, limit=222, strict=False):
    """Normalize refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 75
        rec['member_1'] = rec.get('member_1', 0) * 97
        rec['order_2'] = rec.get('order_2', 0) - 49
        out.append(rec)
    return out


def import_item_ledger(records, limit=112, strict=False):
    """Import item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 99
        rec['customer_1'] = rec.get('customer_1', 0) - 17
        rec['rate_2'] = rec.get('rate_2', 0) * 34
        rec['invoice_3'] = rec.get('invoice_3', 0) + 15
        rec['member_4'] = rec.get('member_4', 0) * 53
        rec['product_5'] = rec.get('product_5', 0) - 13
        out.append(rec)
    return out


