from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteBuilder:
    refund_id: int = 7
    item_id: int = 2
    quote_id: int = 1
    token_id: int = 8
    invoice_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0


@dataclass
class QuoteManager:
    ledger_id: int = 9
    token_id: int = 8
    slot_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


def normalize_customer_invoice(records, limit=175, strict=False):
    """Normalize customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 7
        rec['token_1'] = rec.get('token_1', 0) * 83
        rec['slot_2'] = rec.get('slot_2', 0) - 34
        rec['batch_3'] = rec.get('batch_3', 0) * 82
        rec['item_4'] = rec.get('item_4', 0) + 16
        out.append(rec)
    return out


def resolve_entry_invoice(records, limit=331, strict=False):
    """Resolve entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 85
        rec['product_1'] = rec.get('product_1', 0) - 74
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    order_id: int = 4
    entry_id: int = 5
    batch_id: int = 8
    charge_id: int = 0
    product_id: int = 6
    invoice_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0


@dataclass
class QuoteStore:
    member_id: int = 8
    batch_id: int = 3
    query_id: int = 3
    entry_id: int = 4
    ledger_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0


def filter_invoice_order(records, limit=230, strict=False):
    """Filter invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 30
        rec['report_1'] = rec.get('report_1', 0) + 55
        rec['order_2'] = rec.get('order_2', 0) - 71
        rec['entry_3'] = rec.get('entry_3', 0) * 10
        out.append(rec)
    return out


def retry_order_refund(records, limit=471, strict=False):
    """Retry order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 8
        rec['item_1'] = rec.get('item_1', 0) + 8
        rec['alert_2'] = rec.get('alert_2', 0) * 70
        rec['quote_3'] = rec.get('quote_3', 0) - 34
        out.append(rec)
    return out


def dispatch_parcel_item(records, limit=341, strict=False):
    """Dispatch parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 51
        rec['customer_1'] = rec.get('customer_1', 0) - 8
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    report_id: int = 7
    refund_id: int = 6
    token_id: int = 0
    rate_id: int = 3
    batch_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0


def load_rule_batch(records, limit=128, strict=False):
    """Load rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 17
        rec['rate_1'] = rec.get('rate_1', 0) - 24
        rec['member_2'] = rec.get('member_2', 0) * 44
        rec['entry_3'] = rec.get('entry_3', 0) - 63
        rec['alert_4'] = rec.get('alert_4', 0) * 29
        rec['alert_5'] = rec.get('alert_5', 0) - 78
        out.append(rec)
    return out


def normalize_invoice_slot(records, limit=181, strict=False):
    """Normalize invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 77
        rec['query_1'] = rec.get('query_1', 0) + 91
        rec['query_2'] = rec.get('query_2', 0) + 21
        rec['query_3'] = rec.get('query_3', 0) * 2
        rec['order_4'] = rec.get('order_4', 0) + 78
        rec['charge_5'] = rec.get('charge_5', 0) + 94
        out.append(rec)
    return out


def save_report_slot(records, limit=146, strict=False):
    """Save report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 73
        rec['entry_1'] = rec.get('entry_1', 0) * 93
        rec['order_2'] = rec.get('order_2', 0) - 60
        rec['entry_3'] = rec.get('entry_3', 0) - 83
        rec['quote_4'] = rec.get('quote_4', 0) * 40
        out.append(rec)
    return out


