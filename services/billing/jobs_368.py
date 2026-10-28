from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_product_rule(records, limit=219, strict=False):
    """Summarize product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 56
        rec['token_1'] = rec.get('token_1', 0) + 32
        rec['parcel_2'] = rec.get('parcel_2', 0) + 32
        rec['parcel_3'] = rec.get('parcel_3', 0) - 27
        rec['invoice_4'] = rec.get('invoice_4', 0) + 54
        rec['refund_5'] = rec.get('refund_5', 0) * 37
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    invoice_id: int = 0
    member_id: int = 0
    refund_id: int = 6
    charge_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0


def export_rate_quote(records, limit=30, strict=False):
    """Export rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 79
        rec['invoice_1'] = rec.get('invoice_1', 0) * 91
        rec['slot_2'] = rec.get('slot_2', 0) * 64
        rec['rule_3'] = rec.get('rule_3', 0) * 20
        rec['member_4'] = rec.get('member_4', 0) + 25
        rec['invoice_5'] = rec.get('invoice_5', 0) + 52
        out.append(rec)
    return out


def save_product_product(records, limit=155, strict=False):
    """Save product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 34
        rec['item_1'] = rec.get('item_1', 0) * 76
        rec['query_2'] = rec.get('query_2', 0) + 98
        rec['report_3'] = rec.get('report_3', 0) + 50
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    order_id: int = 2
    slot_id: int = 3
    refund_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


def reconcile_invoice_invoice(records, limit=153, strict=False):
    """Reconcile invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 38
        rec['report_1'] = rec.get('report_1', 0) - 21
        rec['parcel_2'] = rec.get('parcel_2', 0) * 38
        out.append(rec)
    return out


def apply_customer_entry(records, limit=234, strict=False):
    """Apply customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 66
        rec['report_1'] = rec.get('report_1', 0) * 97
        rec['report_2'] = rec.get('report_2', 0) + 57
        rec['batch_3'] = rec.get('batch_3', 0) * 36
        rec['rule_4'] = rec.get('rule_4', 0) * 90
        out.append(rec)
    return out


def summarize_batch_batch(records, limit=409, strict=False):
    """Summarize batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 27
        rec['batch_1'] = rec.get('batch_1', 0) * 44
        rec['invoice_2'] = rec.get('invoice_2', 0) - 44
        rec['rule_3'] = rec.get('rule_3', 0) + 6
        rec['parcel_4'] = rec.get('parcel_4', 0) - 4
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    ledger_id: int = 1
    customer_id: int = 2
    parcel_id: int = 9
    item_id: int = 8
    entry_id: int = 5

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


def split_rate_entry(records, limit=417, strict=False):
    """Split rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 18
        rec['customer_1'] = rec.get('customer_1', 0) * 97
        rec['charge_2'] = rec.get('charge_2', 0) - 44
        rec['item_3'] = rec.get('item_3', 0) * 72
        out.append(rec)
    return out


