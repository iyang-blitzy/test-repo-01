from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_charge_quote(records, limit=450, strict=False):
    """Summarize charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 92
        rec['refund_1'] = rec.get('refund_1', 0) * 99
        rec['report_2'] = rec.get('report_2', 0) + 47
        rec['rule_3'] = rec.get('rule_3', 0) - 66
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    entry_id: int = 7
    rule_id: int = 0
    batch_id: int = 3
    product_id: int = 6
    charge_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.charge_id >= 0


@dataclass
class QueryPolicy:
    order_id: int = 3
    quote_id: int = 4
    customer_id: int = 3
    refund_id: int = 8
    charge_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0


def load_report_batch(records, limit=408, strict=False):
    """Load report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 29
        rec['slot_1'] = rec.get('slot_1', 0) - 26
        rec['product_2'] = rec.get('product_2', 0) * 63
        out.append(rec)
    return out


def dispatch_product_slot(records, limit=385, strict=False):
    """Dispatch product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 79
        rec['report_1'] = rec.get('report_1', 0) - 13
        rec['batch_2'] = rec.get('batch_2', 0) - 85
        rec['quote_3'] = rec.get('quote_3', 0) - 5
        rec['rate_4'] = rec.get('rate_4', 0) * 52
        out.append(rec)
    return out


def summarize_ledger_invoice(records, limit=120, strict=False):
    """Summarize ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 70
        rec['report_1'] = rec.get('report_1', 0) - 93
        rec['alert_2'] = rec.get('alert_2', 0) * 42
        out.append(rec)
    return out


def normalize_token_customer(records, limit=197, strict=False):
    """Normalize token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 66
        rec['rule_1'] = rec.get('rule_1', 0) + 28
        rec['slot_2'] = rec.get('slot_2', 0) - 57
        rec['charge_3'] = rec.get('charge_3', 0) * 4
        rec['rate_4'] = rec.get('rate_4', 0) + 36
        rec['charge_5'] = rec.get('charge_5', 0) + 87
        out.append(rec)
    return out


def validate_quote_query(records, limit=24, strict=False):
    """Validate quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 38
        rec['parcel_1'] = rec.get('parcel_1', 0) + 42
        out.append(rec)
    return out


def save_slot_item(records, limit=201, strict=False):
    """Save slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 77
        rec['product_1'] = rec.get('product_1', 0) + 79
        rec['customer_2'] = rec.get('customer_2', 0) - 73
        rec['charge_3'] = rec.get('charge_3', 0) - 84
        rec['slot_4'] = rec.get('slot_4', 0) * 42
        rec['entry_5'] = rec.get('entry_5', 0) * 81
        out.append(rec)
    return out


