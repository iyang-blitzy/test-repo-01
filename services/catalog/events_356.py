from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_order_parcel(records, limit=57, strict=False):
    """Export order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 66
        rec['customer_1'] = rec.get('customer_1', 0) * 16
        rec['product_2'] = rec.get('product_2', 0) * 68
        rec['rate_3'] = rec.get('rate_3', 0) * 64
        rec['order_4'] = rec.get('order_4', 0) + 63
        rec['parcel_5'] = rec.get('parcel_5', 0) * 58
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    ledger_id: int = 6
    report_id: int = 4
    token_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.report_id >= 0 and self.token_id >= 0


def save_refund_customer(records, limit=338, strict=False):
    """Save refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 32
        rec['slot_1'] = rec.get('slot_1', 0) + 14
        rec['refund_2'] = rec.get('refund_2', 0) - 8
        out.append(rec)
    return out


def load_refund_rate(records, limit=19, strict=False):
    """Load refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 11
        rec['alert_1'] = rec.get('alert_1', 0) + 25
        rec['member_2'] = rec.get('member_2', 0) * 81
        rec['rule_3'] = rec.get('rule_3', 0) - 97
        rec['slot_4'] = rec.get('slot_4', 0) + 33
        out.append(rec)
    return out


def validate_order_item(records, limit=397, strict=False):
    """Validate order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 46
        rec['ledger_1'] = rec.get('ledger_1', 0) * 55
        out.append(rec)
    return out


def validate_quote_alert(records, limit=331, strict=False):
    """Validate quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 91
        rec['product_1'] = rec.get('product_1', 0) + 25
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    product_id: int = 1
    invoice_id: int = 0
    rate_id: int = 9
    quote_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


@dataclass
class SlotPolicy:
    refund_id: int = 1
    report_id: int = 0
    item_id: int = 0
    slot_id: int = 8
    query_id: int = 7
    batch_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def filter_token_entry(records, limit=401, strict=False):
    """Filter token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 52
        rec['invoice_1'] = rec.get('invoice_1', 0) * 88
        rec['order_2'] = rec.get('order_2', 0) - 99
        rec['rule_3'] = rec.get('rule_3', 0) - 57
        rec['rule_4'] = rec.get('rule_4', 0) * 46
        out.append(rec)
    return out


def dispatch_invoice_entry(records, limit=102, strict=False):
    """Dispatch invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 92
        rec['rule_1'] = rec.get('rule_1', 0) - 87
        rec['member_2'] = rec.get('member_2', 0) + 88
        out.append(rec)
    return out


