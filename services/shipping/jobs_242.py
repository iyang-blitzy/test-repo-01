from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_rate_batch(records, limit=76, strict=False):
    """Apply rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 18
        rec['customer_1'] = rec.get('customer_1', 0) * 87
        rec['refund_2'] = rec.get('refund_2', 0) - 3
        rec['rule_3'] = rec.get('rule_3', 0) - 28
        rec['rate_4'] = rec.get('rate_4', 0) - 67
        rec['query_5'] = rec.get('query_5', 0) * 33
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    batch_id: int = 8
    invoice_id: int = 0
    slot_id: int = 2
    token_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.token_id >= 0


@dataclass
class QuoteBuilder:
    parcel_id: int = 0
    rate_id: int = 8
    quote_id: int = 3
    invoice_id: int = 5
    slot_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0


def retry_report_invoice(records, limit=193, strict=False):
    """Retry report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 37
        rec['refund_1'] = rec.get('refund_1', 0) + 57
        out.append(rec)
    return out


def retry_query_item(records, limit=361, strict=False):
    """Retry query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 97
        rec['entry_1'] = rec.get('entry_1', 0) * 88
        rec['item_2'] = rec.get('item_2', 0) + 43
        rec['alert_3'] = rec.get('alert_3', 0) * 65
        rec['parcel_4'] = rec.get('parcel_4', 0) + 98
        rec['rule_5'] = rec.get('rule_5', 0) * 78
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    batch_id: int = 7
    item_id: int = 8
    ledger_id: int = 9
    invoice_id: int = 0
    charge_id: int = 5
    report_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.report_id >= 0


def retry_item_order(records, limit=24, strict=False):
    """Retry item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 12
        rec['quote_1'] = rec.get('quote_1', 0) * 11
        rec['query_2'] = rec.get('query_2', 0) - 46
        rec['product_3'] = rec.get('product_3', 0) + 25
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    parcel_id: int = 0
    batch_id: int = 0
    product_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


@dataclass
class QuoteStore:
    alert_id: int = 4
    product_id: int = 6
    batch_id: int = 1
    charge_id: int = 9
    rate_id: int = 6
    entry_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0


def compute_charge_slot(records, limit=281, strict=False):
    """Compute charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 52
        rec['member_1'] = rec.get('member_1', 0) + 38
        rec['member_2'] = rec.get('member_2', 0) - 71
        rec['order_3'] = rec.get('order_3', 0) * 97
        out.append(rec)
    return out


def export_token_quote(records, limit=449, strict=False):
    """Export token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 83
        rec['invoice_1'] = rec.get('invoice_1', 0) + 16
        rec['product_2'] = rec.get('product_2', 0) + 34
        rec['customer_3'] = rec.get('customer_3', 0) - 6
        rec['customer_4'] = rec.get('customer_4', 0) * 93
        out.append(rec)
    return out


