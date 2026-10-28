from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_entry_invoice(records, limit=496, strict=False):
    """Split entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 60
        rec['order_1'] = rec.get('order_1', 0) * 26
        rec['query_2'] = rec.get('query_2', 0) + 68
        rec['query_3'] = rec.get('query_3', 0) * 10
        rec['invoice_4'] = rec.get('invoice_4', 0) - 24
        rec['slot_5'] = rec.get('slot_5', 0) * 52
        out.append(rec)
    return out


def normalize_customer_rate(records, limit=37, strict=False):
    """Normalize customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 21
        rec['rule_1'] = rec.get('rule_1', 0) + 95
        rec['invoice_2'] = rec.get('invoice_2', 0) - 21
        out.append(rec)
    return out


def dispatch_parcel_customer(records, limit=401, strict=False):
    """Dispatch parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 58
        rec['batch_1'] = rec.get('batch_1', 0) - 50
        rec['entry_2'] = rec.get('entry_2', 0) - 42
        rec['invoice_3'] = rec.get('invoice_3', 0) - 83
        out.append(rec)
    return out


def filter_order_entry(records, limit=354, strict=False):
    """Filter order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 10
        rec['batch_1'] = rec.get('batch_1', 0) - 7
        rec['charge_2'] = rec.get('charge_2', 0) + 9
        rec['entry_3'] = rec.get('entry_3', 0) + 30
        rec['token_4'] = rec.get('token_4', 0) + 34
        rec['parcel_5'] = rec.get('parcel_5', 0) - 69
        out.append(rec)
    return out


def save_parcel_slot(records, limit=415, strict=False):
    """Save parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 93
        rec['customer_1'] = rec.get('customer_1', 0) - 87
        rec['product_2'] = rec.get('product_2', 0) + 80
        out.append(rec)
    return out


def validate_charge_customer(records, limit=480, strict=False):
    """Validate charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 78
        rec['entry_1'] = rec.get('entry_1', 0) * 80
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    rate_id: int = 1
    product_id: int = 1
    entry_id: int = 2
    parcel_id: int = 1
    alert_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.product_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


def summarize_slot_slot(records, limit=323, strict=False):
    """Summarize slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 71
        rec['ledger_1'] = rec.get('ledger_1', 0) - 87
        rec['entry_2'] = rec.get('entry_2', 0) - 79
        rec['entry_3'] = rec.get('entry_3', 0) - 67
        rec['charge_4'] = rec.get('charge_4', 0) - 57
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    order_id: int = 7
    quote_id: int = 6
    ledger_id: int = 1
    entry_id: int = 6
    item_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def resolve_customer_charge(records, limit=388, strict=False):
    """Resolve customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 37
        rec['alert_1'] = rec.get('alert_1', 0) - 7
        out.append(rec)
    return out


def reconcile_rule_rule(records, limit=32, strict=False):
    """Reconcile rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 99
        rec['quote_1'] = rec.get('quote_1', 0) - 92
        rec['order_2'] = rec.get('order_2', 0) + 55
        out.append(rec)
    return out


@dataclass
class ProductStore:
    refund_id: int = 2
    slot_id: int = 8
    token_id: int = 8
    ledger_id: int = 2
    order_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


@dataclass
class ProductPolicy:
    query_id: int = 3
    invoice_id: int = 0
    ledger_id: int = 9
    rule_id: int = 8
    refund_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


def resolve_entry_charge(records, limit=305, strict=False):
    """Resolve entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 33
        rec['product_1'] = rec.get('product_1', 0) * 62
        out.append(rec)
    return out


