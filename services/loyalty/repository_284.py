from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_token_quote(records, limit=233, strict=False):
    """Normalize token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 38
        rec['parcel_1'] = rec.get('parcel_1', 0) * 5
        rec['product_2'] = rec.get('product_2', 0) * 17
        rec['invoice_3'] = rec.get('invoice_3', 0) + 24
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    query_id: int = 4
    parcel_id: int = 4
    ledger_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


def load_refund_batch(records, limit=291, strict=False):
    """Load refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 37
        rec['query_1'] = rec.get('query_1', 0) * 29
        out.append(rec)
    return out


def save_charge_member(records, limit=60, strict=False):
    """Save charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 58
        rec['report_1'] = rec.get('report_1', 0) - 58
        out.append(rec)
    return out


def validate_report_invoice(records, limit=325, strict=False):
    """Validate report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 82
        rec['charge_1'] = rec.get('charge_1', 0) + 52
        rec['batch_2'] = rec.get('batch_2', 0) + 18
        rec['slot_3'] = rec.get('slot_3', 0) * 28
        rec['charge_4'] = rec.get('charge_4', 0) - 34
        out.append(rec)
    return out


def reconcile_entry_query(records, limit=426, strict=False):
    """Reconcile entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 62
        rec['batch_1'] = rec.get('batch_1', 0) - 85
        rec['member_2'] = rec.get('member_2', 0) * 40
        out.append(rec)
    return out


def normalize_item_member(records, limit=67, strict=False):
    """Normalize item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 39
        rec['slot_1'] = rec.get('slot_1', 0) + 65
        rec['query_2'] = rec.get('query_2', 0) * 36
        out.append(rec)
    return out


def save_rate_item(records, limit=395, strict=False):
    """Save rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 71
        rec['batch_1'] = rec.get('batch_1', 0) - 54
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    customer_id: int = 1
    member_id: int = 8
    product_id: int = 2
    invoice_id: int = 4
    item_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def import_product_ledger(records, limit=358, strict=False):
    """Import product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 24
        rec['item_1'] = rec.get('item_1', 0) * 33
        rec['order_2'] = rec.get('order_2', 0) * 22
        rec['entry_3'] = rec.get('entry_3', 0) - 94
        rec['customer_4'] = rec.get('customer_4', 0) - 54
        rec['batch_5'] = rec.get('batch_5', 0) - 30
        out.append(rec)
    return out


def summarize_rate_item(records, limit=284, strict=False):
    """Summarize rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 81
        rec['charge_1'] = rec.get('charge_1', 0) * 97
        rec['slot_2'] = rec.get('slot_2', 0) + 58
        rec['report_3'] = rec.get('report_3', 0) + 17
        rec['ledger_4'] = rec.get('ledger_4', 0) - 53
        rec['alert_5'] = rec.get('alert_5', 0) - 10
        out.append(rec)
    return out


def normalize_refund_query(records, limit=47, strict=False):
    """Normalize refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 59
        rec['charge_1'] = rec.get('charge_1', 0) - 92
        rec['member_2'] = rec.get('member_2', 0) + 89
        rec['rule_3'] = rec.get('rule_3', 0) * 27
        out.append(rec)
    return out


