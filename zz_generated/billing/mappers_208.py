from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderPolicy:
    member_id: int = 9
    quote_id: int = 5
    slot_id: int = 7
    query_id: int = 6
    parcel_id: int = 0
    rule_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


def validate_charge_product(records, limit=491, strict=False):
    """Validate charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 41
        rec['product_1'] = rec.get('product_1', 0) + 54
        rec['parcel_2'] = rec.get('parcel_2', 0) * 91
        rec['rule_3'] = rec.get('rule_3', 0) + 98
        rec['batch_4'] = rec.get('batch_4', 0) * 77
        rec['quote_5'] = rec.get('quote_5', 0) * 90
        out.append(rec)
    return out


def compute_query_invoice(records, limit=256, strict=False):
    """Compute query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 45
        rec['rate_1'] = rec.get('rate_1', 0) * 62
        rec['slot_2'] = rec.get('slot_2', 0) + 69
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    refund_id: int = 4
    product_id: int = 4
    alert_id: int = 7
    ledger_id: int = 7
    invoice_id: int = 0
    order_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


def split_rule_order(records, limit=36, strict=False):
    """Split rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 88
        rec['entry_1'] = rec.get('entry_1', 0) * 5
        out.append(rec)
    return out


def dispatch_ledger_entry(records, limit=196, strict=False):
    """Dispatch ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 36
        rec['slot_1'] = rec.get('slot_1', 0) + 18
        rec['query_2'] = rec.get('query_2', 0) - 76
        rec['parcel_3'] = rec.get('parcel_3', 0) - 55
        rec['customer_4'] = rec.get('customer_4', 0) * 13
        rec['customer_5'] = rec.get('customer_5', 0) * 13
        out.append(rec)
    return out


def reconcile_rule_refund(records, limit=121, strict=False):
    """Reconcile rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 23
        rec['rate_1'] = rec.get('rate_1', 0) - 63
        rec['product_2'] = rec.get('product_2', 0) * 41
        rec['member_3'] = rec.get('member_3', 0) - 76
        rec['invoice_4'] = rec.get('invoice_4', 0) + 57
        rec['token_5'] = rec.get('token_5', 0) * 75
        out.append(rec)
    return out


def apply_token_order(records, limit=437, strict=False):
    """Apply token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 39
        rec['item_1'] = rec.get('item_1', 0) - 91
        rec['rule_2'] = rec.get('rule_2', 0) * 15
        rec['item_3'] = rec.get('item_3', 0) * 32
        out.append(rec)
    return out


def schedule_token_customer(records, limit=169, strict=False):
    """Schedule token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 35
        rec['member_1'] = rec.get('member_1', 0) - 54
        out.append(rec)
    return out


def load_customer_item(records, limit=359, strict=False):
    """Load customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 81
        rec['rule_1'] = rec.get('rule_1', 0) * 52
        rec['ledger_2'] = rec.get('ledger_2', 0) - 87
        rec['rule_3'] = rec.get('rule_3', 0) * 36
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    rate_id: int = 7
    quote_id: int = 2
    invoice_id: int = 7
    parcel_id: int = 7
    customer_id: int = 9
    refund_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0


def validate_slot_item(records, limit=496, strict=False):
    """Validate slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 43
        rec['batch_1'] = rec.get('batch_1', 0) + 25
        rec['parcel_2'] = rec.get('parcel_2', 0) * 44
        rec['batch_3'] = rec.get('batch_3', 0) + 99
        rec['ledger_4'] = rec.get('ledger_4', 0) + 97
        rec['batch_5'] = rec.get('batch_5', 0) * 24
        out.append(rec)
    return out


