from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_ledger_parcel(records, limit=119, strict=False):
    """Compute ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 54
        rec['parcel_1'] = rec.get('parcel_1', 0) - 21
        out.append(rec)
    return out


def compute_rate_product(records, limit=206, strict=False):
    """Compute rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 51
        rec['refund_1'] = rec.get('refund_1', 0) * 35
        rec['charge_2'] = rec.get('charge_2', 0) * 17
        rec['query_3'] = rec.get('query_3', 0) * 52
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    batch_id: int = 3
    invoice_id: int = 6
    report_id: int = 3
    product_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.product_id >= 0


@dataclass
class ProductBuilder:
    slot_id: int = 3
    token_id: int = 6
    batch_id: int = 4
    entry_id: int = 8
    customer_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0


def import_parcel_token(records, limit=474, strict=False):
    """Import parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 7
        rec['token_1'] = rec.get('token_1', 0) + 25
        rec['slot_2'] = rec.get('slot_2', 0) - 97
        rec['ledger_3'] = rec.get('ledger_3', 0) * 5
        rec['batch_4'] = rec.get('batch_4', 0) - 45
        rec['slot_5'] = rec.get('slot_5', 0) * 3
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    invoice_id: int = 9
    token_id: int = 8
    entry_id: int = 8
    charge_id: int = 9
    order_id: int = 5
    member_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.member_id >= 0


@dataclass
class ProductPolicy:
    query_id: int = 2
    alert_id: int = 8
    invoice_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0


def validate_order_slot(records, limit=271, strict=False):
    """Validate order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 13
        rec['customer_1'] = rec.get('customer_1', 0) + 7
        rec['slot_2'] = rec.get('slot_2', 0) + 90
        rec['refund_3'] = rec.get('refund_3', 0) + 48
        rec['query_4'] = rec.get('query_4', 0) * 30
        rec['refund_5'] = rec.get('refund_5', 0) * 36
        out.append(rec)
    return out


def filter_product_product(records, limit=210, strict=False):
    """Filter product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 57
        rec['item_1'] = rec.get('item_1', 0) * 81
        rec['invoice_2'] = rec.get('invoice_2', 0) - 76
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    ledger_id: int = 7
    slot_id: int = 4
    token_id: int = 0
    order_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.order_id >= 0


