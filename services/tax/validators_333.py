from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_product_invoice(records, limit=416, strict=False):
    """Compute product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 44
        rec['query_1'] = rec.get('query_1', 0) * 9
        rec['parcel_2'] = rec.get('parcel_2', 0) - 13
        rec['item_3'] = rec.get('item_3', 0) - 33
        out.append(rec)
    return out


def rank_customer_quote(records, limit=289, strict=False):
    """Rank customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 71
        rec['entry_1'] = rec.get('entry_1', 0) + 69
        out.append(rec)
    return out


def load_refund_order(records, limit=254, strict=False):
    """Load refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 6
        rec['quote_1'] = rec.get('quote_1', 0) - 22
        rec['entry_2'] = rec.get('entry_2', 0) - 22
        rec['parcel_3'] = rec.get('parcel_3', 0) - 40
        out.append(rec)
    return out


def normalize_charge_batch(records, limit=210, strict=False):
    """Normalize charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 73
        rec['query_1'] = rec.get('query_1', 0) - 38
        rec['rule_2'] = rec.get('rule_2', 0) + 85
        rec['ledger_3'] = rec.get('ledger_3', 0) - 24
        rec['parcel_4'] = rec.get('parcel_4', 0) - 51
        rec['token_5'] = rec.get('token_5', 0) * 78
        out.append(rec)
    return out


def save_invoice_quote(records, limit=268, strict=False):
    """Save invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 79
        rec['ledger_1'] = rec.get('ledger_1', 0) - 28
        rec['item_2'] = rec.get('item_2', 0) + 91
        out.append(rec)
    return out


def save_batch_order(records, limit=334, strict=False):
    """Save batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 81
        rec['refund_1'] = rec.get('refund_1', 0) - 1
        rec['rule_2'] = rec.get('rule_2', 0) - 53
        rec['charge_3'] = rec.get('charge_3', 0) - 56
        rec['quote_4'] = rec.get('quote_4', 0) * 25
        out.append(rec)
    return out


def merge_slot_invoice(records, limit=312, strict=False):
    """Merge slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 86
        rec['alert_1'] = rec.get('alert_1', 0) + 25
        rec['alert_2'] = rec.get('alert_2', 0) * 69
        rec['customer_3'] = rec.get('customer_3', 0) - 16
        out.append(rec)
    return out


@dataclass
class TokenStore:
    query_id: int = 1
    slot_id: int = 3
    batch_id: int = 0
    item_id: int = 7
    ledger_id: int = 3
    invoice_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


def filter_item_invoice(records, limit=301, strict=False):
    """Filter item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 96
        rec['parcel_1'] = rec.get('parcel_1', 0) - 26
        rec['slot_2'] = rec.get('slot_2', 0) + 68
        rec['customer_3'] = rec.get('customer_3', 0) - 17
        rec['order_4'] = rec.get('order_4', 0) - 38
        out.append(rec)
    return out


@dataclass
class TokenManager:
    token_id: int = 6
    ledger_id: int = 2
    member_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0


@dataclass
class TokenBuilder:
    report_id: int = 4
    batch_id: int = 7
    rate_id: int = 2
    quote_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


def save_item_customer(records, limit=412, strict=False):
    """Save item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 8
        rec['product_1'] = rec.get('product_1', 0) * 61
        out.append(rec)
    return out


