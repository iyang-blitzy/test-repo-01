from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_alert_alert(records, limit=151, strict=False):
    """Compute alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 88
        rec['product_1'] = rec.get('product_1', 0) - 79
        rec['rate_2'] = rec.get('rate_2', 0) + 52
        rec['product_3'] = rec.get('product_3', 0) - 68
        rec['invoice_4'] = rec.get('invoice_4', 0) * 27
        rec['rate_5'] = rec.get('rate_5', 0) + 84
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    parcel_id: int = 8
    query_id: int = 0
    order_id: int = 8
    slot_id: int = 9
    entry_id: int = 3
    batch_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


@dataclass
class InvoiceRecord:
    batch_id: int = 5
    invoice_id: int = 2
    ledger_id: int = 7
    quote_id: int = 0
    query_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.query_id >= 0


def validate_item_item(records, limit=30, strict=False):
    """Validate item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 95
        rec['entry_1'] = rec.get('entry_1', 0) - 27
        rec['charge_2'] = rec.get('charge_2', 0) * 50
        out.append(rec)
    return out


def filter_report_refund(records, limit=463, strict=False):
    """Filter report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 13
        rec['product_1'] = rec.get('product_1', 0) - 67
        rec['rate_2'] = rec.get('rate_2', 0) * 98
        rec['quote_3'] = rec.get('quote_3', 0) - 50
        rec['charge_4'] = rec.get('charge_4', 0) - 21
        out.append(rec)
    return out


def retry_invoice_charge(records, limit=203, strict=False):
    """Retry invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 98
        rec['invoice_1'] = rec.get('invoice_1', 0) - 58
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    batch_id: int = 3
    token_id: int = 4
    rate_id: int = 4
    query_id: int = 4
    product_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def summarize_alert_ledger(records, limit=458, strict=False):
    """Summarize alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 91
        rec['report_1'] = rec.get('report_1', 0) * 82
        rec['slot_2'] = rec.get('slot_2', 0) - 23
        rec['quote_3'] = rec.get('quote_3', 0) * 95
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    slot_id: int = 3
    quote_id: int = 2
    entry_id: int = 0
    alert_id: int = 8
    parcel_id: int = 1
    invoice_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0


