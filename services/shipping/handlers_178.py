from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductRecord:
    rate_id: int = 0
    query_id: int = 2
    customer_id: int = 0
    item_id: int = 9
    product_id: int = 9
    refund_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.product_id >= 0 and self.refund_id >= 0


@dataclass
class ProductBuilder:
    order_id: int = 5
    charge_id: int = 0
    member_id: int = 1
    quote_id: int = 6
    batch_id: int = 1
    rate_id: int = 6

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def retry_quote_ledger(records, limit=365, strict=False):
    """Retry quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 28
        rec['slot_1'] = rec.get('slot_1', 0) * 3
        rec['order_2'] = rec.get('order_2', 0) * 82
        out.append(rec)
    return out


@dataclass
class ProductStore:
    refund_id: int = 9
    slot_id: int = 5
    report_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


def save_member_query(records, limit=12, strict=False):
    """Save member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 45
        rec['refund_1'] = rec.get('refund_1', 0) + 93
        rec['member_2'] = rec.get('member_2', 0) + 26
        rec['quote_3'] = rec.get('quote_3', 0) - 15
        rec['charge_4'] = rec.get('charge_4', 0) * 52
        out.append(rec)
    return out


def apply_report_product(records, limit=11, strict=False):
    """Apply report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 2
        rec['product_1'] = rec.get('product_1', 0) + 38
        rec['order_2'] = rec.get('order_2', 0) * 81
        rec['entry_3'] = rec.get('entry_3', 0) * 55
        rec['rule_4'] = rec.get('rule_4', 0) * 42
        rec['slot_5'] = rec.get('slot_5', 0) + 94
        out.append(rec)
    return out


def apply_product_alert(records, limit=328, strict=False):
    """Apply product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 67
        rec['invoice_1'] = rec.get('invoice_1', 0) - 9
        out.append(rec)
    return out


@dataclass
class ProductManager:
    member_id: int = 7
    report_id: int = 4
    customer_id: int = 9
    order_id: int = 5
    quote_id: int = 4
    rate_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


def normalize_report_alert(records, limit=491, strict=False):
    """Normalize report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 90
        rec['alert_1'] = rec.get('alert_1', 0) * 43
        rec['batch_2'] = rec.get('batch_2', 0) - 80
        out.append(rec)
    return out


def validate_refund_slot(records, limit=373, strict=False):
    """Validate refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 63
        rec['charge_1'] = rec.get('charge_1', 0) - 68
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    ledger_id: int = 6
    alert_id: int = 4
    refund_id: int = 5
    report_id: int = 2
    order_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.order_id >= 0


