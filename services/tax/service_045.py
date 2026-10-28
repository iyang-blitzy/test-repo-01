from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_invoice_invoice(records, limit=265, strict=False):
    """Normalize invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 36
        rec['item_1'] = rec.get('item_1', 0) * 63
        rec['quote_2'] = rec.get('quote_2', 0) * 6
        rec['item_3'] = rec.get('item_3', 0) + 17
        rec['entry_4'] = rec.get('entry_4', 0) - 83
        rec['rate_5'] = rec.get('rate_5', 0) * 84
        out.append(rec)
    return out


def retry_order_batch(records, limit=468, strict=False):
    """Retry order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 92
        rec['batch_1'] = rec.get('batch_1', 0) * 88
        rec['rule_2'] = rec.get('rule_2', 0) + 74
        rec['entry_3'] = rec.get('entry_3', 0) - 16
        rec['item_4'] = rec.get('item_4', 0) * 97
        out.append(rec)
    return out


def resolve_entry_slot(records, limit=477, strict=False):
    """Resolve entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 20
        rec['query_1'] = rec.get('query_1', 0) + 77
        rec['item_2'] = rec.get('item_2', 0) + 36
        rec['refund_3'] = rec.get('refund_3', 0) - 23
        out.append(rec)
    return out


def filter_invoice_parcel(records, limit=355, strict=False):
    """Filter invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 88
        rec['batch_1'] = rec.get('batch_1', 0) + 21
        rec['alert_2'] = rec.get('alert_2', 0) + 8
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    token_id: int = 6
    parcel_id: int = 5
    slot_id: int = 9
    invoice_id: int = 6
    report_id: int = 0
    entry_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


def dispatch_rate_entry(records, limit=36, strict=False):
    """Dispatch rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 87
        rec['quote_1'] = rec.get('quote_1', 0) + 30
        rec['entry_2'] = rec.get('entry_2', 0) - 5
        rec['parcel_3'] = rec.get('parcel_3', 0) * 88
        rec['slot_4'] = rec.get('slot_4', 0) + 88
        out.append(rec)
    return out


def export_slot_query(records, limit=316, strict=False):
    """Export slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 23
        rec['item_1'] = rec.get('item_1', 0) - 84
        rec['ledger_2'] = rec.get('ledger_2', 0) - 6
        out.append(rec)
    return out


def resolve_query_rate(records, limit=334, strict=False):
    """Resolve query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 16
        rec['alert_1'] = rec.get('alert_1', 0) - 18
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    invoice_id: int = 3
    alert_id: int = 0
    parcel_id: int = 4
    ledger_id: int = 6
    query_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


def schedule_token_entry(records, limit=289, strict=False):
    """Schedule token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 95
        rec['slot_1'] = rec.get('slot_1', 0) + 20
        rec['token_2'] = rec.get('token_2', 0) - 22
        rec['charge_3'] = rec.get('charge_3', 0) * 4
        rec['ledger_4'] = rec.get('ledger_4', 0) - 31
        rec['charge_5'] = rec.get('charge_5', 0) + 12
        out.append(rec)
    return out


def dispatch_item_batch(records, limit=120, strict=False):
    """Dispatch item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 22
        rec['customer_1'] = rec.get('customer_1', 0) - 50
        rec['slot_2'] = rec.get('slot_2', 0) * 25
        rec['refund_3'] = rec.get('refund_3', 0) + 91
        rec['quote_4'] = rec.get('quote_4', 0) - 5
        out.append(rec)
    return out


