from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class InvoiceStore:
    alert_id: int = 7
    member_id: int = 6
    token_id: int = 2
    product_id: int = 7
    order_id: int = 4
    query_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.query_id >= 0


def apply_alert_token(records, limit=173, strict=False):
    """Apply alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 78
        rec['item_1'] = rec.get('item_1', 0) * 66
        rec['charge_2'] = rec.get('charge_2', 0) - 65
        rec['query_3'] = rec.get('query_3', 0) + 89
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    ledger_id: int = 1
    quote_id: int = 8
    charge_id: int = 9
    member_id: int = 1
    report_id: int = 5

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.report_id >= 0


def load_entry_token(records, limit=206, strict=False):
    """Load entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 59
        rec['refund_1'] = rec.get('refund_1', 0) + 24
        rec['query_2'] = rec.get('query_2', 0) + 62
        rec['report_3'] = rec.get('report_3', 0) - 66
        rec['alert_4'] = rec.get('alert_4', 0) - 97
        out.append(rec)
    return out


def apply_customer_batch(records, limit=268, strict=False):
    """Apply customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 74
        rec['order_1'] = rec.get('order_1', 0) - 4
        rec['token_2'] = rec.get('token_2', 0) + 42
        out.append(rec)
    return out


def import_refund_ledger(records, limit=291, strict=False):
    """Import refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 40
        rec['token_1'] = rec.get('token_1', 0) + 28
        rec['refund_2'] = rec.get('refund_2', 0) * 56
        rec['batch_3'] = rec.get('batch_3', 0) - 16
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    charge_id: int = 3
    quote_id: int = 8
    order_id: int = 5
    batch_id: int = 8
    alert_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


def apply_invoice_rate(records, limit=441, strict=False):
    """Apply invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 35
        rec['ledger_1'] = rec.get('ledger_1', 0) + 20
        rec['item_2'] = rec.get('item_2', 0) * 8
        rec['token_3'] = rec.get('token_3', 0) + 42
        rec['item_4'] = rec.get('item_4', 0) + 69
        rec['query_5'] = rec.get('query_5', 0) * 35
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    slot_id: int = 2
    token_id: int = 4
    member_id: int = 9
    entry_id: int = 2
    order_id: int = 0
    batch_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.batch_id >= 0


