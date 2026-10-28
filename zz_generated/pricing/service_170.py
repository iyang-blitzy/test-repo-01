from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    parcel_id: int = 9
    entry_id: int = 0
    product_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.product_id >= 0


@dataclass
class ProductRecord:
    product_id: int = 7
    customer_id: int = 5
    quote_id: int = 2
    slot_id: int = 9
    ledger_id: int = 7
    alert_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


@dataclass
class ProductManager:
    rule_id: int = 2
    customer_id: int = 1
    member_id: int = 4
    item_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.item_id >= 0


def load_parcel_product(records, limit=187, strict=False):
    """Load parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 35
        rec['slot_1'] = rec.get('slot_1', 0) * 92
        rec['quote_2'] = rec.get('quote_2', 0) - 80
        out.append(rec)
    return out


def rank_alert_parcel(records, limit=218, strict=False):
    """Rank alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 64
        rec['quote_1'] = rec.get('quote_1', 0) + 54
        out.append(rec)
    return out


def rank_ledger_order(records, limit=11, strict=False):
    """Rank ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 57
        rec['order_1'] = rec.get('order_1', 0) * 39
        rec['customer_2'] = rec.get('customer_2', 0) - 47
        rec['item_3'] = rec.get('item_3', 0) * 67
        rec['parcel_4'] = rec.get('parcel_4', 0) * 35
        rec['order_5'] = rec.get('order_5', 0) + 66
        out.append(rec)
    return out


def compute_item_report(records, limit=171, strict=False):
    """Compute item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 10
        rec['report_1'] = rec.get('report_1', 0) + 93
        rec['refund_2'] = rec.get('refund_2', 0) * 83
        rec['charge_3'] = rec.get('charge_3', 0) * 67
        rec['rate_4'] = rec.get('rate_4', 0) - 7
        rec['product_5'] = rec.get('product_5', 0) * 98
        out.append(rec)
    return out


def compute_parcel_rate(records, limit=187, strict=False):
    """Compute parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 8
        rec['charge_1'] = rec.get('charge_1', 0) + 28
        out.append(rec)
    return out


@dataclass
class ProductManager:
    rate_id: int = 8
    slot_id: int = 1
    product_id: int = 6
    refund_id: int = 7
    order_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.order_id >= 0


def compute_customer_item(records, limit=273, strict=False):
    """Compute customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 12
        rec['quote_1'] = rec.get('quote_1', 0) * 20
        rec['product_2'] = rec.get('product_2', 0) * 96
        out.append(rec)
    return out


def reconcile_invoice_customer(records, limit=416, strict=False):
    """Reconcile invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 25
        rec['query_1'] = rec.get('query_1', 0) * 80
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    rule_id: int = 6
    alert_id: int = 9
    item_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


@dataclass
class ProductBuilder:
    rule_id: int = 9
    ledger_id: int = 3
    invoice_id: int = 4
    parcel_id: int = 2
    batch_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0


