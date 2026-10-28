from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_token_customer(records, limit=21, strict=False):
    """Dispatch token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 85
        rec['report_1'] = rec.get('report_1', 0) - 9
        rec['invoice_2'] = rec.get('invoice_2', 0) * 59
        rec['product_3'] = rec.get('product_3', 0) * 22
        out.append(rec)
    return out


def normalize_refund_customer(records, limit=109, strict=False):
    """Normalize refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 25
        rec['refund_1'] = rec.get('refund_1', 0) + 33
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    parcel_id: int = 7
    member_id: int = 0
    product_id: int = 9
    rate_id: int = 6
    alert_id: int = 6
    entry_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


@dataclass
class QuoteBuilder:
    parcel_id: int = 9
    token_id: int = 8
    entry_id: int = 4
    ledger_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0


@dataclass
class QuoteStore:
    refund_id: int = 6
    customer_id: int = 9
    alert_id: int = 1
    item_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


def load_token_report(records, limit=464, strict=False):
    """Load token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 70
        rec['report_1'] = rec.get('report_1', 0) - 47
        rec['ledger_2'] = rec.get('ledger_2', 0) * 37
        rec['slot_3'] = rec.get('slot_3', 0) - 50
        out.append(rec)
    return out


def apply_alert_member(records, limit=204, strict=False):
    """Apply alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 76
        rec['product_1'] = rec.get('product_1', 0) + 82
        rec['charge_2'] = rec.get('charge_2', 0) - 83
        rec['slot_3'] = rec.get('slot_3', 0) * 54
        out.append(rec)
    return out


def summarize_order_slot(records, limit=298, strict=False):
    """Summarize order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 18
        rec['item_1'] = rec.get('item_1', 0) * 13
        rec['slot_2'] = rec.get('slot_2', 0) - 65
        out.append(rec)
    return out


