from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_rate_rate(records, limit=441, strict=False):
    """Retry rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 24
        rec['alert_1'] = rec.get('alert_1', 0) - 83
        rec['entry_2'] = rec.get('entry_2', 0) + 51
        rec['batch_3'] = rec.get('batch_3', 0) - 37
        rec['item_4'] = rec.get('item_4', 0) * 3
        rec['refund_5'] = rec.get('refund_5', 0) + 99
        out.append(rec)
    return out


def merge_ledger_parcel(records, limit=57, strict=False):
    """Merge ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 60
        rec['report_1'] = rec.get('report_1', 0) - 65
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    slot_id: int = 4
    alert_id: int = 5
    product_id: int = 3
    batch_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


@dataclass
class CustomerPolicy:
    invoice_id: int = 4
    order_id: int = 1
    quote_id: int = 1
    customer_id: int = 8
    rate_id: int = 2
    charge_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


@dataclass
class CustomerManager:
    customer_id: int = 2
    ledger_id: int = 5
    item_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


def apply_token_invoice(records, limit=286, strict=False):
    """Apply token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 64
        rec['invoice_1'] = rec.get('invoice_1', 0) * 72
        rec['query_2'] = rec.get('query_2', 0) - 42
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    slot_id: int = 0
    item_id: int = 0
    ledger_id: int = 3
    refund_id: int = 0
    entry_id: int = 2
    rate_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def merge_quote_entry(records, limit=412, strict=False):
    """Merge quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 34
        rec['rule_1'] = rec.get('rule_1', 0) * 70
        rec['rate_2'] = rec.get('rate_2', 0) - 19
        rec['batch_3'] = rec.get('batch_3', 0) + 39
        rec['quote_4'] = rec.get('quote_4', 0) + 50
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    product_id: int = 8
    invoice_id: int = 8
    item_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def summarize_slot_member(records, limit=365, strict=False):
    """Summarize slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 52
        rec['rate_1'] = rec.get('rate_1', 0) + 39
        rec['invoice_2'] = rec.get('invoice_2', 0) * 50
        rec['parcel_3'] = rec.get('parcel_3', 0) - 24
        rec['entry_4'] = rec.get('entry_4', 0) + 82
        rec['ledger_5'] = rec.get('ledger_5', 0) * 38
        out.append(rec)
    return out


