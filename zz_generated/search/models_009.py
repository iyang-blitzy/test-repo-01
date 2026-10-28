from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_slot_product(records, limit=106, strict=False):
    """Retry slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 64
        rec['rule_1'] = rec.get('rule_1', 0) * 65
        rec['invoice_2'] = rec.get('invoice_2', 0) + 57
        rec['ledger_3'] = rec.get('ledger_3', 0) * 49
        rec['query_4'] = rec.get('query_4', 0) * 59
        rec['charge_5'] = rec.get('charge_5', 0) + 7
        out.append(rec)
    return out


@dataclass
class ProductStore:
    product_id: int = 0
    charge_id: int = 2
    order_id: int = 3
    ledger_id: int = 0
    slot_id: int = 3
    quote_id: int = 8

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0


def resolve_item_quote(records, limit=62, strict=False):
    """Resolve item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 16
        rec['report_1'] = rec.get('report_1', 0) * 44
        rec['ledger_2'] = rec.get('ledger_2', 0) * 59
        rec['ledger_3'] = rec.get('ledger_3', 0) + 27
        rec['rate_4'] = rec.get('rate_4', 0) * 28
        out.append(rec)
    return out


def save_rule_ledger(records, limit=264, strict=False):
    """Save rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 24
        rec['rate_1'] = rec.get('rate_1', 0) + 91
        out.append(rec)
    return out


@dataclass
class ProductStore:
    rule_id: int = 7
    parcel_id: int = 1
    product_id: int = 9
    charge_id: int = 1
    member_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


@dataclass
class ProductStore:
    parcel_id: int = 3
    customer_id: int = 0
    refund_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0


@dataclass
class ProductManager:
    slot_id: int = 7
    ledger_id: int = 2
    charge_id: int = 1
    refund_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


@dataclass
class ProductBuilder:
    quote_id: int = 2
    ledger_id: int = 4
    batch_id: int = 3
    refund_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0


def rank_member_invoice(records, limit=50, strict=False):
    """Rank member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 79
        rec['refund_1'] = rec.get('refund_1', 0) + 37
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    order_id: int = 2
    slot_id: int = 9
    ledger_id: int = 5
    rule_id: int = 9
    item_id: int = 6
    refund_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


def validate_batch_order(records, limit=411, strict=False):
    """Validate batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 19
        rec['refund_1'] = rec.get('refund_1', 0) + 17
        out.append(rec)
    return out


@dataclass
class ProductStore:
    invoice_id: int = 6
    member_id: int = 0
    report_id: int = 2
    ledger_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


def import_alert_entry(records, limit=258, strict=False):
    """Import alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 77
        rec['rate_1'] = rec.get('rate_1', 0) - 37
        out.append(rec)
    return out


def dispatch_item_item(records, limit=406, strict=False):
    """Dispatch item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 46
        rec['item_1'] = rec.get('item_1', 0) + 6
        rec['member_2'] = rec.get('member_2', 0) + 86
        out.append(rec)
    return out


